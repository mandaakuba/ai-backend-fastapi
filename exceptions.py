# Isi file exceptions.py
class SultanError(Exception):
    def __init__(self, pesan_khusus: str):
        self.pesan_khusus = pesan_khusus