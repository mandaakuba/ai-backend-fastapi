from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from day4 import AIModelLog, User
from database import get_db
from schemas import LogCreate, LogResponse
# Asumsi fungsi keamanan dipindah ke security.py atau biarkan di main kalau lu mau
from security import get_current_user 

router = APIRouter(prefix="/logs", tags=["Database CRUD"])

@router.post("/", response_model=LogResponse)
def tambah_log(log_masuk: LogCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    log_baru = AIModelLog(model_name=log_masuk.model_name, accuracy=log_masuk.accuracy)
    db.add(log_baru)
    db.commit()
    db.refresh(log_baru)
    return log_baru

@router.get("/", response_model=List[LogResponse])
def lihat_semua_log(limit: int = 10, skip: int = 0, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    semua_log = db.query(AIModelLog).offset(skip).limit(limit).all()
    return semua_log

@router.put("/{log_id}", response_model=LogResponse)
def update_log(log_id: int, log_update: LogCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    log_lama = db.query(AIModelLog).filter(AIModelLog.id == log_id).first()
    if not log_lama:
        raise HTTPException(status_code=404, detail="Waduh, data log tidak ditemukan bos!")
    log_lama.model_name = log_update.model_name
    log_lama.accuracy = log_update.accuracy
    db.commit()
    db.refresh(log_lama)
    return log_lama

@router.delete("/{log_id}")
def hapus_log(log_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    log_hapus = db.query(AIModelLog).filter(AIModelLog.id == log_id).first()
    if not log_hapus:
        raise HTTPException(status_code=404, detail="Data udah gak ada atau emang salah ID.")
    db.delete(log_hapus)
    db.commit()
    return {"message": f"Sukses! Log AI dengan ID {log_id} berhasil dihapus."}