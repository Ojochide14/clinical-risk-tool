from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from database import Base

class Trial(Base):
    __tablename__ = "trials"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    phase = Column(String)
    sponsor = Column(String)

class Risk(Base):
    __tablename__ = "risks"

    id = Column(Integer, primary_key=True, index=True)
    trial_id = Column(Integer, ForeignKey("trials.id"))
    category = Column(String)
    description = Column(String)
    likelihood = Column(Integer)
    impact = Column(Integer)
    severity_score = Column(Integer)
    status = Column(String)
    escalated = Column(Boolean, default=False)
