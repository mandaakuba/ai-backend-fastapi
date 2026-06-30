import jwt
from datetime import datetime, timedelta
from passlib.context import CryptContext
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

# Import koneksi DB dan Model (Ganti 'day4' jadi 'models' kalau lu udah ganti nama file class database-nya)
from database import get_db
from day4 import User

# --- KONFIGURASI RAHASIA ---
SECRET_KEY = "super_rahasia_bismillah_kaya_2026"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

# --- INISIALISASI TOOLS ---
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# --- FUNGSI HASH & VERIFIKASI ---
def verifikasi_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def dapatkan_hash_password(password):
    return pwd_context.hash(password)

def buat_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# --- FUNGSI SATPAM JWT (Ini yang tadi ketinggalan!) ---
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Token tidak valid atau lu belum login bos!",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Dekode/bongkar paksa isi token pake Secret Key kita
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except jwt.PyJWTError:
        # Kalau tokennya palsu, editan, atau udah kadaluwarsa, lapor ke satpam
        raise credentials_exception
        
    # Cek apakah user yang punya token ini beneran terdaftar di DB
    user = db.query(User).filter(User.username == username).first()
    if user is None:
        raise credentials_exception
    return user # Mengembalikan data user yang sah