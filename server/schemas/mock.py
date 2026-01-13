from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
from uuid import UUID

class MockInterview(BaseModel):
    id: int #set as primary key
    # jsonMockResp: str
    jobPosition:str
    jobDesc:str
    jobExperience:str
    # start_time: datetime
    # end_time: datetime
    # mock_id : int 

class Question(BaseModel):
    question:str
    answer:str
class Questionnare(BaseModel):
    mock_id:UUID
    questions: List[Question]