from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import models.score as models_score
import models.match as models_match
import schemas.score_schema as schemas
from database import get_db
from routers.auth import get_current_user # Dependency untuk keamanan JWT

router = APIRouter(prefix="/scores", tags=["Scoring Management"])

@router.post("/", response_model=schemas.ScoreResponse, status_code=status.HTTP_201_CREATED)
def input_score(
    score: schemas.ScoreCreate, 
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user) # Memastikan hanya user login yang bisa akses
):
    """
    Menginput nilai untuk sebuah pertandingan.
    Validasi:
    1. Cek apakah Match ID ada.
    2. Skor divalidasi oleh Pydantic (60-80).
    3. Otomatis mengambil judge_id dari user yang sedang login.
    """
    # 1. Pastikan pertandingan yang akan dinilai ada di database
    db_match = db.query(models_match.Match).filter(models_match.Match.id == score.match_id).first()
    if not db_match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Pertandingan tidak ditemukan. Tidak bisa memberikan nilai."
        )
    
    # 2. Simpan nilai ke database menggunakan ID dari juri yang login
    db_score = models_score.Score(
        **score.model_dump(),
        judge_id=current_user.id # Menggunakan ID asli dari token JWT
    )
    
    db.add(db_score)
    db.commit()
    db.refresh(db_score)
    return db_score

@router.get("/", response_model=List[schemas.ScoreResponse])
def read_all_scores(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Melihat semua data penilaian (Hanya untuk user yang login)."""
    return db.query(models_score.Score).all()

@router.get("/match/{match_id}", response_model=List[schemas.ScoreResponse])
def read_scores_by_match(
    match_id: int, 
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Melihat daftar nilai khusus untuk satu pertandingan tertentu."""
    scores = db.query(models_score.Score).filter(models_score.Score.match_id == match_id).all()
    if not scores:
        raise HTTPException(status_code=404, detail="Belum ada penilaian untuk pertandingan ini.")
    return scores

@router.delete("/{score_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_score(
    score_id: int, 
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Menghapus lembar penilaian.
    Hanya bisa dilakukan oleh Admin (Pengecekan role dilakukan di level ini).
    """
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Akses ditolak: Hanya Admin yang dapat menghapus nilai."
        )
        
    db_score = db.query(models_score.Score).filter(models_score.Score.id == score_id).first()
    if not db_score:
        raise HTTPException(status_code=404, detail="Data penilaian tidak ditemukan")
    
    db.delete(db_score)
    db.commit()
    return None