from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Sesuaikan URL ini sama konfigurasi Docker lu kemarin ya bos
# Format: postgresql://[user]:[password]@[host]:[port]/[nama_db]
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:password@127.0.0.1:5433/postgres"

# Mesin utama buat nyambung ke database
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Pabrik buat bikin sesi/koneksi tiap kali ada request masuk
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Cetakan dasar buat semua tabel (models) lu nanti
Base = declarative_base()

# --- FUNGSI DEPENDENCY INJECTION ---
# Ini yang dipanggil sama Depends(get_db) di router-router lu
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()