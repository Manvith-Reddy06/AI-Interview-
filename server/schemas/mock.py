from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class MockInterview(BaseModel):
    id: int #set as primary key
    jsonMockResp: str
    jobPosition:str
    jobDesc:str
    jobExperience:str
    start_time: datetime
    end_time: datetime
    mock_id : int 

