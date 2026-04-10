from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Database akan disimpan dalam file debate_tab.db
SQLALCHEMY_DATABASE_URL = "sqlite:///./debate_tab.db"

# Inilah variabel 'engine' yang dicari oleh main.py
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    """Base class untuk semua model SQLAlchemy"""
    pass

def get_db():
    """Dependency untuk mendapatkan session database di setiap request"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()