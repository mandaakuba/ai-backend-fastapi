from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

# Import database dan router yang udah dipisah
from day4 import engine, Base # (Atau models kalau udah lu ganti)
from routers import auth, logs, ai_tasks

# Import error buatan lu
from exceptions import SultanError

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Backend API (Enterprise Edition)")

@app.exception_handler(SultanError)
async def sultan_error_handler(request: Request, exc: SultanError):
    return JSONResponse(
        status_code=418,
        content={"status": "GAGAL_TOTAL", "bos_bilang": exc.pesan_khusus}
    )

app.include_router(auth.router)
app.include_router(logs.router)
app.include_router(ai_tasks.router)