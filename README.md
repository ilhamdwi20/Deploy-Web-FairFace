# FairFace Detection Web App

Projek ini adalah aplikasi web berbasis Flask yang menggunakan Deep Learning (TensorFlow/Keras) untuk mendeteksi atribut wajah seperti **Ras**, **Jenis Kelamin**, dan **Usia** dari gambar yang diunggah atau input kamera.

## Fitur Utama

-   **Deteksi AI Akurat**: Menggunakan model CNN yang dioptimalkan (`fairface_cnn_optimized.h5`).
-   **Antarmuka Pengguna Modern**: Dashboard responsif untuk kemudahan penggunaan.
-   **Dukungan Multi-bahasa**: Mendukung Bahasa Indonesia dan Bahasa Inggris.
-   **Keamanan Dasar**: Sistem login sederhana untuk akses dashboard.

## Struktur Projek

```
Folder Deploy Projek/
├── app.py              # File utama aplikasi Flask
├── models/             # Folder penyimanan model AI (.h5)
├── static/             # Aset statis (CSS, JS, Uploads)
├── templates/          # Template HTML (Jinja2)
├── messages.py         # File translasi bahasa
├── model_loader.py     # Script utility untuk memuat model
├── requirements.txt    # Daftar dependensi Python
└── README.md           # Dokumentasi ini
```

## Prasyarat

Pastikan Anda telah menginstal:
-   Python 3.8 atau lebih baru.
-   pip (Python package manager).

## Cara Instalasi

1.  **Clone atau Unduh Repository ini.**

2.  **Buat Virtual Environment (Disarankan):**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # Linux/Mac
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependensi:**
    ```bash
    pip install -r requirements.txt
    ```

## Cara Menjalankan Aplikasi

1.  Pastikan virtual environment telah aktif.
2.  Jalankan aplikasi dengan perintah:
    ```bash
    python app.py
    ```
3.  Buka browser dan akses alamat:
    `http://localhost:5000`

## Akun Login Default

Untuk masuk ke dashboard, gunakan kredensial berikut:
-   **Username**: `admin`
-   **Password**: `admin`

## Catatan Tambahan

-   Model AI terletak di folder `models/`. Pastikan file `fairface_cnn_optimized.h5` ada sebelum menjalankan aplikasi.
-   Gambar yang diunggah akan disimpan sementara di `static/uploads`.

---
© 2026 FairFace Detection Project.
