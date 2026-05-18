from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, Response, UploadFile, status
from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Analysis, User
from app.schemas import AnalysisListItem, AnalysisResult
from app.security import get_current_user, get_user_from_token
from app.services.analyzer import analyze_resume, dumps, loads
from app.services.pdf import extract_pdf_text

router = APIRouter(prefix="/analyses", tags=["analyses"])


def serialize_analysis(analysis: Analysis) -> AnalysisResult:
    return AnalysisResult(
        id=analysis.id,
        resume_filename=analysis.resume_filename,
        target_role=analysis.target_role,
        score=analysis.score,
        matched_skills=loads(analysis.matched_skills),
        missing_skills=loads(analysis.missing_skills),
        suggestions=loads(analysis.suggestions),
        interview_questions=loads(analysis.interview_questions),
        feedback=analysis.feedback,
        created_at=analysis.created_at,
    )


@router.post("", response_model=AnalysisResult, status_code=status.HTTP_201_CREATED)
async def create_analysis(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    target_role: str = Form("Software Engineer"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> AnalysisResult:
    if len(job_description.strip()) < 80:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Job description must be at least 80 characters.")

    resume_text = await extract_pdf_text(resume)
    result = analyze_resume(resume_text, job_description, target_role.strip() or "Software Engineer")
    analysis = Analysis(
        user_id=current_user.id,
        resume_filename=resume.filename or "resume.pdf",
        target_role=target_role.strip() or "Software Engineer",
        job_description=job_description.strip(),
        resume_text=resume_text,
        score=result["score"],
        matched_skills=dumps(result["matched_skills"]),
        missing_skills=dumps(result["missing_skills"]),
        suggestions=dumps(result["suggestions"]),
        interview_questions=dumps(result["interview_questions"]),
        feedback=result["feedback"],
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    return serialize_analysis(analysis)


@router.get("", response_model=list[AnalysisListItem])
def list_analyses(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[AnalysisListItem]:
    rows = db.scalars(
        select(Analysis).where(Analysis.user_id == current_user.id).order_by(desc(Analysis.created_at))
    ).all()
    return [
        AnalysisListItem(
            id=row.id,
            resume_filename=row.resume_filename,
            target_role=row.target_role,
            score=row.score,
            missing_skills=loads(row.missing_skills),
            created_at=row.created_at,
        )
        for row in rows
    ]


@router.get("/{analysis_id}", response_model=AnalysisResult)
def get_analysis(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> AnalysisResult:
    analysis = db.scalar(select(Analysis).where(Analysis.id == analysis_id, Analysis.user_id == current_user.id))
    if not analysis:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis not found.")
    return serialize_analysis(analysis)


@router.get("/{analysis_id}/report")
def download_report(
    analysis_id: int,
    access_token: str = Query(...),
    db: Session = Depends(get_db),
) -> Response:
    current_user = get_user_from_token(access_token, db)
    analysis = db.scalar(select(Analysis).where(Analysis.id == analysis_id, Analysis.user_id == current_user.id))
    if not analysis:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis not found.")

    matched = loads(analysis.matched_skills)
    missing = loads(analysis.missing_skills)
    suggestions = loads(analysis.suggestions)
    questions = loads(analysis.interview_questions)
    body = f"""# HireLens AI Resume Report

Target role: {analysis.target_role}
Resume: {analysis.resume_filename}
ATS match score: {analysis.score}/100

## Matched skills
{chr(10).join(f"- {skill}" for skill in matched) or "- None detected"}

## Missing skills
{chr(10).join(f"- {skill}" for skill in missing) or "- None detected"}

## Project and resume suggestions
{chr(10).join(f"- {item}" for item in suggestions)}

## Interview questions
{chr(10).join(f"- {item}" for item in questions)}

## Feedback
{analysis.feedback}
"""
    filename = f"hirelens-report-{analysis.id}.md"
    return Response(
        body,
        media_type="text/markdown",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
