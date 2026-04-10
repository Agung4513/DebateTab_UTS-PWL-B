from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default="judge")  # admin atau judge

    # Relasi: Juri bisa memberikan banyak penilaian (Score)
    scores = relationship("Score", back_populates="judge")
