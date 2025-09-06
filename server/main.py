# main.py
from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from server.database import get_db, engine
from server.schemas.mock import MockInterview
from server.models.mock_model import MockInterview as MockInterviewModel, Base

app = FastAPI()

# Create all tables
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Hello from FastAPI"}
@app.post("/interview")
def create_interview(interview: MockInterview, db:Session=Depends(get_db)):
    db_interview=MockInterviewModel(**interview.dict())
    db.add(db_interview)
    db.commit()
    db.refresh(db_interview)
    return db_interview