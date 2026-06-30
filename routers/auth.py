from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

# Import dari file sebelah
from day4 import User
from security import dapatkan_hash_password, verifikasi_password, buat_access_token
# Note: pastikan file database.py atau main_api.py lama lu punya fungsi get_db
from database import get_db 

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register")
def register_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    if len(form_data.password) > 72:
         raise HTTPException(status_code=400, detail="Password terlalu panjang! Maksimal 72 karakter.")
    user_lama = db.query(User).filter(User.username == form_data.username).first()
    if user_lama:
        raise HTTPException(status_code=400, detail="Username sudah kedaftar bos!")
    password_acak = dapatkan_hash_password(form_data.password)
    user_baru = User(username=form_data.username, hashed_password=password_acak)
    db.add(user_baru)
    db.commit()
    db.refresh(user_baru)
    return {"message": f"User {user_baru.username} sukses dibuat!"}
    
@router.post("/login")
def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verifikasi_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Username atau password salah!")
    token = buat_access_token(data={"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}