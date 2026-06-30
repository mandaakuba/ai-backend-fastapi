# 1. Pake OS dasar Linux standar yang udah dipasangin Python versi 3.11
FROM python:3.11-slim

# 2. Setel folder kerja utama di dalam mesin Linux Docker nanti
WORKDIR /app

# 3. Copy file daftar belanjaan dari laptop ke dalam Docker
COPY requirements.txt .

# 4. Install semua library di dalam mesin Docker tanpa perlu venv lagi 
# (karena mesin kontainernya sendiri udah terisolasi dari laptop lu)
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy seluruh isi kodingan dari laptop (folder day4) ke dalam mesin Docker
COPY . .

# 6. Buka gerbang port 8000 biar bisa diintip dari luar kontainer
EXPOSE 8000

# 7. Perintah pamungkas untuk nyalain Uvicorn saat kontainer dihidupkan
CMD ["uvicorn", "main_api:app", "--host", "0.0.0.0", "--port", "8000"]