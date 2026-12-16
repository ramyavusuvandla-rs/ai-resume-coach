"""Pydantic models that define the structure of the LLM output."""

from pydantic import BaseModel, Field


class SkillGap(BaseModel):
    skill: str = Field(description="Skill or requirement from the job description that is missing or weak in the resume")
    importance: str = Field(description="One of: high, medium, low")
    suggestion: str = Field(description="Practical, honest advice on how to close this gap")


class ImprovedBullet(BaseModel):
    original: str = Field(description="Original bullet point taken from the resume")
    improved: str = Field(description="Rewritten bullet using a strong action verb, relevant keywords and only facts present in the resume")
    reason: str = Field(description="Brief explanation of what was improved")


class InterviewQuestion(BaseModel):
    question: str = Field(description="Likely interview question for this role")
    category: str = Field(description="One of: technical, behavioral, project")
    tip: str = Field(description="Short guidance on how to answer, based on the candidate's resume")


class AnalysisResult(BaseModel):
    match_score: int = Field(description="Overall resume-to-job match score from 0 to 100")
    summary: str = Field(description="Two to three sentence overall assessment")
    matched_skills: list[str] = Field(description="Skills required by the job that are clearly present in the resume")
    skill_gaps: list[SkillGap]
    improved_bullets: list[ImprovedBullet]
    interview_questions: list[InterviewQuestion]
