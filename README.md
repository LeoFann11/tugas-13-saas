# Twelve-Factor SaaS Application (Python — Tugas 13)

Implementasi 3 prinsip Twelve-Factor App:
1. **Codebase**: Satu repositori Git untuk front-end dan back-end.
2. **Dependencies**: Deklarasi eksplisit menggunakan `requirements.txt`.
3. **Development Configuration**: Pemisahan konfigurasi menggunakan `.env` dan `.env.example`.

## Cara Menjalankan
1. Back-End:
   cd backend; pip install -r requirements.txt; python app.py
2. Front-End (terminal terpisah):
   cd frontend; python -m http.server 5500