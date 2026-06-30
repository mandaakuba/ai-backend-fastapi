from fastapi.testclient import TestClient
from main_api import app

client = TestClient(app)

def test_akses_halaman_docs():
    response = client.get("/openapi.json")
    assert response.status_code == 200

def test_register_user_berhasil():
    # Ini data yang bakal dikirim, sesuaikan dengan form pydantic lu
    payload_dummy = {
        "username": "tester", 
        "email": "test@contoh.com",
        "password": "Password123",
        "nama_lengkap": "Orang Baik" # Gue tambahin nama_lengkap buat jaga-jaga kalau form lu butuh ini
    }
    
    response = client.post("/auth/register", data=payload_dummy)
    
    # Kalau masih error 422, print() ini bakal ngebocorin pesan error dari fastapi
    print(response.json())
    
    assert response.status_code in [200, 201]

def test_register_user_tanpa_email():
    payload_rusak = {
        "password": "Password123"
    }
    response = client.post("/auth/register", json=payload_rusak)
    assert response.status_code == 422