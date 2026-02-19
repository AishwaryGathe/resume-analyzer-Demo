from sqlalchemy import Column, Integer, String, Text
from .database import Base

class ResumeRoast(Base):
    __tablename__ = "resume_roasts"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255))
    roast_text = Column(Text)
