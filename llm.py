"""LLM client wrapper. All model-specific code lives in this file."""

'''import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import ValidationError

from prompts import SYSTEM_PROMPT, build_user_prompt
from schemas import AnalysisResult

load_dotenv()

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")


def _get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Add it to a .env file in the project folder."
        )
    return genai.Client(api_key=api_key)


def analyze_resume(resume_text: str, jd_text: str, max_retries: int = 2) -> AnalysisResult:
    """Analyze a resume against a job description and return validated, structured output.

    Retries when the model returns output that does not match the schema.
    """
    client = _get_client()
    last_error = None

    for _ in range(max_retries + 1):
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=build_user_prompt(resume_text, jd_text),
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
                response_schema=AnalysisResult,
                temperature=0.3,
            ),
        )
        try:
            result = AnalysisResult.model_validate_json(response.text)
            result.match_score = max(0, min(100, result.match_score))
            return result
        except (ValidationError, ValueError, TypeError) as error:
            last_error = error

    raise RuntimeError(
        "The model returned an invalid response after several attempts."
    ) from last_error
'''
"""LLM client wrapper. All model-specific code lives in this file."""

import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors
from pydantic import ValidationError

from prompts import SYSTEM_PROMPT, build_user_prompt
from schemas import AnalysisResult

load_dotenv()

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")


def _get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Add it to your environment or Streamlit Secrets."
        )

    return genai.Client(api_key=api_key)


def analyze_resume(
    resume_text: str,
    jd_text: str,
    max_retries: int = 3
) -> AnalysisResult:

    client = _get_client()
    last_error = None

    for attempt in range(max_retries + 1):

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=build_user_prompt(resume_text, jd_text),
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    response_mime_type="application/json",
                    response_schema=AnalysisResult,
                    temperature=0.3,
                ),
            )

            result = AnalysisResult.model_validate_json(response.text)

            result.match_score = max(
                0, min(100, result.match_score)
            )

            return result

        except errors.APIError as error:

            last_error = error

            retryable_codes = [429, 500, 502, 503, 504]

            if error.code not in retryable_codes:
                raise

            if attempt == max_retries:
                break

            wait_time = 2 ** (attempt + 1)

            print(
                f"Gemini API temporarily unavailable. "
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)

        except (ValidationError, ValueError, TypeError) as error:

            last_error = error

            if attempt == max_retries:
                break

            time.sleep(2 ** (attempt + 1))

    raise RuntimeError(
        "Resume analysis failed after multiple attempts. "
        "Please try again later."
    ) from last_error
