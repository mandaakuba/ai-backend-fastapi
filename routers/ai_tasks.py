import os
import time
import google.generativeai as genai
from fastapi import APIRouter, BackgroundTasks, HTTPException

from schemas import AIRequest
# Tarik error buatan lu dari main (nanti dipindah ke file exceptions.py kalau rajin)
from exceptions import SultanError

router = APIRouter(tags=["AI & Background Tasks"])

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

@router.post("/ai/ask-gemini")
def tanya_gemini(request: AIRequest):
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(request.pertanyaan)
        return {
            "status": "sukses",
            "pertanyaan_asli": request.pertanyaan,
            "jawaban_ai": response.text
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Waduh AI-nya pusing: {str(e)}")

def tugas_ngirim_email(nama_user: str):
    print(f"\n[BACKGROUND] Mulai menyiapkan email untuk {nama_user}...")
    time.sleep(5)
    print(f"[BACKGROUND] TING! Email sukses terkirim ke {nama_user}!\n")

@router.post("/kirim-pesan/{nama}")
def kirim_pesan_kilat(nama: str, background_tasks: BackgroundTasks):
    if nama.lower() == "mantan":
        raise SultanError(pesan_khusus="Haram mengirim pesan ke entitas ini!")
    background_tasks.add_task(tugas_ngirim_email, nama)
    return {"message": "Sukses!", "detail": f"Email untuk {nama} sedang diproses."}

# Fungsi /register/v2 lu juga pindah sini
def kirim_email_selamat_datang(email_tujuan: str, nama: str):
    print(f"⏳ [BACKGROUND] Mulai nyiapin email buat {nama}...")
    time.sleep(5) 
    print(f"✅ [BACKGROUND] Email sukses dikirim ke {email_tujuan}!")

@router.post("/register/v2")
def daftar_user_baru(email: str, nama: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(kirim_email_selamat_datang, email, nama)
    return {
        "status": "Sukses",
        "pesan": f"Akun {nama} berhasil dibuat! Silakan cek inbox email {email} beberapa saat lagi."
    }
