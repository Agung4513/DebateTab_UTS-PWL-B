from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import models.match as models
import schemas.match_schema as schemas
from database import get_db

router = APIRouter(prefix="/matches", tags=["Match Management"])

@router.post("/", response_model=schemas.MatchResponse, status_code=status.HTTP_201_CREATED)
def create_match(match: schemas.MatchCreate, db: Session = Depends(get_db)):
    """
    Membuat pertandingan debat baru (Admin).
    Menerima data mosi, tim pro, tim kontra, dan nomor babak.
    """
    db_match = models.Match(**match.model_dump())
    db.add(db_match)
    db.commit()
    db.refresh(db_match)
    return db_match

@router.get("/", response_model=List[schemas.MatchResponse])
def read_all_matches(db: Session = Depends(get_db)):
    """
    Melihat semua daftar pertandingan yang sudah terdaftar di sistem.
    """
    matches = db.query(models.Match).all()
    return matches

@router.get("/{match_id}", response_model=schemas.MatchResponse)
def read_match_by_id(match_id: int, db: Session = Depends(get_db)):
    """
    Mencari detail satu pertandingan berdasarkan ID spesifik.
    """
    db_match = db.query(models.Match).filter(models.Match.id == match_id).first()
    if db_match is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Pertandingan tidak ditemukan"
        )
    return db_match

@router.put("/{match_id}", response_model=schemas.MatchResponse)
def update_match(match_id: int, match_update: schemas.MatchCreate, db: Session = Depends(get_db)):
    """
    Memperbarui informasi pertandingan (misal: perubahan mosi atau tim).
    """
    db_match = db.query(models.Match).filter(models.Match.id == match_id).first()
    if db_match is None:
        raise HTTPException(status_code=404, detail="Pertandingan tidak ditemukan")
    
    # Update data menggunakan Pydantic V2 model_dump()
    for key, value in match_update.model_dump().items():
        setattr(db_match, key, value)
    
    db.commit()
    db.refresh(db_match)
    return db_match

@router.delete("/{match_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_match(match_id: int, db: Session = Depends(get_db)):
    """
    Menghapus data pertandingan dari sistem.
    Catatan: Akan menghapus semua skor (Score) yang terkait secara otomatis (Cascade).
    """
    db_match = db.query(models.Match).filter(models.Match.id == match_id).first()
    if db_match is None:
        raise HTTPException(status_code=404, detail="Pertandingan tidak ditemukan")
    
    db.delete(db_match)
    db.commit()
    return None