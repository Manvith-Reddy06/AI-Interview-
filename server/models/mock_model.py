from sqlalchemy import Column, Integer, String, DateTime
import uuid
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.postgresql import UUID,JSONB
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
    # job = relationship("Talk", back_populates="speaker")

class History(Base):
    __tablename__ = "History"

    mock_id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True
    )

    questions = Column(JSONB, nullable=False)
