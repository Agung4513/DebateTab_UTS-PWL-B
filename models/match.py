from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime, UTC

class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    round_number = Column(Integer)
    motion = Column(String)  # Topik debat
    pro_team = Column(String) # Nama Tim Pro
    con_team = Column(String) # Nama Tim Kontra
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))

    # Relasi: Satu pertandingan memiliki banyak lembar skor juri
    # Cascade delete memastikan jika match dihapus, skor terkait juga terhapus
    scores = relationship("Score", back_populates="match", cascade="all, delete-orphan")