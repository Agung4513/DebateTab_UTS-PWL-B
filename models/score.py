from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Score(Base):
    __tablename__ = "scores"

    id = Column(Integer, primary_key=True, index=True)
    match_id = Column(Integer, ForeignKey("matches.id"))
    judge_id = Column(Integer, ForeignKey("users.id"))
    
    score_pro = Column(Integer) 
    score_con = Column(Integer) 
    victory = Column(String)     

    # Relasi timbal balik
    match = relationship("Match", back_populates="scores")
    judge = relationship("User", back_populates="scores")