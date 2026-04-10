from fastapi import FastAPI
from database import engine, Base
import models.user, models.match, models.score # Memastikan semua model dimuat
from routers import match_router

# Perintah untuk membuat tabel database SQLite secara otomatis
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DebateTab API",
    description="API Sistem Tabulasi Skor Debat untuk Proyek UTS Pemrograman Web Lanjutan",
    version="1.0.0"
)

# Mendaftarkan router pertandingan agar endpoint-nya aktif
app.include_router(match_router.router)

@app.get("/", tags=["Root"])
def read_root():
    """Endpoint pengecekan status API"""
    return {
        "app": "DebateTab API",
        "status": "Online",
        "docs_url": "/docs"
    }