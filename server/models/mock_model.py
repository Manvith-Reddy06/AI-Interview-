from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class MockInterview(Base):
    __tablename__ = "mock_interview"

    id = Column(Integer, primary_key=True, autoincrement=True)
    jsonMockResp = Column(String)
    jobPosition = Column(String)
    jobDesc = Column(String)
    jobExperience = Column(String)
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    mock_id = Column(Integer)