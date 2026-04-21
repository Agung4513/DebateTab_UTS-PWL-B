from fastapi import FastAPI
from database import engine, Base
import models.user, models.match, models.score
from routers import match_router, auth, score_router

Base.metadata.create_all(bind=engine)

description = """
DebateTab API membantu juri dan admin mengelola tabulasi skor debat secara digital. 🚀

## Fitur:
* **Authentication**: Registrasi dan Login (JWT).
* **Matches**: Manajemen babak pertandingan (Admin).
* **Scores**: Input nilai juri (60-80) dengan proteksi JWT.

**Dibuat oleh:** Agung Allo K (H071241020)
"""

app = FastAPI(
    title="DebateTab - Sistem Tabulasi Debat",
    description=description,
    version="1.0.0",
    contact={
        "name": "Agung Allo K",
        "url": "https://github.com/Agung4513",
    },
    openapi_tags=[
        {"name": "Authentication", "description": "Sistem keamanan dan profil user"},
        {"name": "Match Management", "description": "Pengaturan babak dan mosi debat"},
        {"name": "Scoring Management", "description": "Proses penilaian oleh juri terpilih"},
    ]
)

app.include_router(auth.router)
app.include_router(match_router.router)
app.include_router(score_router.router)

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "API is active", "docs": "/docs"}