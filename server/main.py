from fastapi.middleware.cors import CORSMiddleware
# main.py
from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from server.database import get_db, engine
from server.schemas.mock import MockInterview,Questionnare
from server.models.mock_model import MockInterview as MockInterviewModel, Base,History
import os
from google import genai
from google.genai import types
import json
from uuid import UUID

app = FastAPI()
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# Create all tables
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Hello from FastAPI"}
@app.post("/interview")
def create_interview(interview: MockInterview, db:Session=Depends(get_db)):
    db_interview=MockInterviewModel(**interview.model_dump())
    db.add(db_interview)
    db.commit()
    db.refresh(db_interview)
    return db_interview
def save_generated_questions(
    db: Session,
    data: Questionnare,
):
    db_hist = History(
        mock_id=data.mock_id,
        questions=[q.model_dump() for q in data.questions],
        
    )
    db.add(db_hist)
    db.commit()
    db.refresh(db_hist)
    return db_hist

@app.post("/generate-questions")
async def generate_questions(payload: dict,db:Session=(Depends(get_db))):

    # Extract data from frontend payload
    job_position = payload.get("job_position", "")
    job_description = payload.get("job_description", "")
    experience = payload.get("experience", "")
    mock_id =payload.get("mock_id","")
    # Create prompt
    prompt = f"""`
    You are an interview assistant.
    Generate 5 interview questions in strict JSON format with fields:
    - question
    - answer

    Job Position: {job_position}
    Job Description: {job_description}
    Experience: {experience}

        You are a JSON generator.

    Rules (must follow strictly):
    - Output ONLY valid JSON
    - No explanations
    - No markdown
    - No code blocks
    - No extra text
    - No examples inside answers

    Return a JSON array of EXACTLY 5 objects.
    Each object must contain ONLY:
    - question (string)
    - answer (string)

    Job Position: {job_position}
    Job Description: {job_description}
    Experience: {experience}

    If you violate the format, the response is invalid
    """

    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt)],
        )
    ]

    response = client.models.generate_content(
        model="gemini-2.0-flash",  # ✅ use text model only
        contents=contents,
    )

    # Gemini sometimes returns text with ```json ... ```
    raw_text = response.candidates[0].content.parts[0].text.strip()

    # Clean JSON (remove markdown fences if present)
    if raw_text.startswith("```"):
        raw_text = raw_text.split("```")[1]
        raw_text = raw_text.replace("json", "").strip()

    try:
        parsed = json.loads(raw_text)  # convert to dict
    except json.JSONDecodeError:
        parsed = {"error": "Gemini response not valid JSON", "raw": raw_text}
    questionnaire = Questionnare(
        mock_id=mock_id,
        questions= parsed
    )

    save_generated_questions(db,questionnaire)
    return {
        "MockId":mock_id,
        "questions":parsed
    }




@app.post("/generate-questions-test")
async def generate_questions_test(question:MockInterview,db:Session=(Depends(get_db))):

    # Extract data from frontend payload
    job_position = question.jobPosition
    job_description =question.jobDesc
    experience = question.jobExperience
    mock_id=UUID("f4641560-aa39-4553-98a6-da7ef2525859")

    prompt = f"""`
    You are an interview assistant.
    Generate 5 interview questions in strict JSON format with fields:
    - question
    - answer

    Job Position: {job_position}
    Job Description: {job_description}
    Experience: {experience}

        You are a JSON generator.

    Rules (must follow strictly):
    - Output ONLY valid JSON
    - No explanations
    - No markdown
    - No code blocks
    - No extra text
    - No examples inside answers

    Return a JSON array of EXACTLY 5 objects.
    Each object must contain ONLY:
    - question (string)
    - answer (string)

    Job Position: {job_position}
    Job Description: {job_description}
    Experience: {experience}

    If you violate the format, the response is invalid
    """

    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt)],
        )
    ]

    response = client.models.generate_content(
        model="gemini-2.0-flash",  # ✅ use text model only
        contents=contents,
    )

    # Gemini sometimes returns text with ```json ... ```
    raw_text = response.candidates[0].content.parts[0].text.strip()

    # Clean JSON (remove markdown fences if present)
    if raw_text.startswith("```"):
        raw_text = raw_text.split("```")[1]
        raw_text = raw_text.replace("json", "").strip()

    try:
        parsed = json.loads(raw_text)  # convert to dict
    except json.JSONDecodeError:
        parsed = {"error": "Gemini response not valid JSON", "raw": raw_text}
    questionnaire = Questionnare(
        mock_id=mock_id,
        questions= parsed
    )

    save_generated_questions(db,questionnaire)
    return {
        "MockId":mock_id,
        "questions":parsed
    }

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
