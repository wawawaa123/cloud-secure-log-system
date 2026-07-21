# Cloud Secure Log System

##  Deskripsi

Cloud Secure Log System adalah aplikasi web sederhana yang dikembangkan menggunakan framework Flask untuk mengimplementasikan sistem autentikasi pengguna dan monitoring aktivitas berbasis cloud. Aplikasi ini mencatat setiap aktivitas penting pengguna, seperti login berhasil, login gagal, akses dashboard, dan logout menggunakan Python Logging, kemudian mengirimkan log tersebut ke Better Stack Logtail sebagai media monitoring secara real-time.

Proyek ini dibuat sebagai implementasi konsep **Cloud Computing** dan **Keamanan Informasi**, dengan memanfaatkan layanan cloud hosting PythonAnywhere dan platform monitoring Better Stack.

---

##  Tujuan Proyek

- Membangun aplikasi web berbasis Flask dengan sistem autentikasi pengguna.
- Menerapkan mekanisme pencatatan aktivitas (activity logging).
- Mengintegrasikan aplikasi dengan Better Stack Logtail sebagai layanan cloud logging.
- Melakukan deployment aplikasi pada layanan cloud PythonAnywhere.
- Menerapkan beberapa aspek keamanan seperti HTTPS, Session Authentication, Environment Variable, dan Monitoring Log.

---

##  Fitur Utama

- Login Authentication
- Logout Authentication
- Session Management
- Dashboard
- Activity Logging
- Monitoring menggunakan Better Stack Logtail
- Deployment pada PythonAnywhere

---

##  Teknologi yang Digunakan

| Teknologi | Keterangan |
|-----------|------------|
| Python | Bahasa Pemrograman |
| Flask | Web Framework |
| SQLite | Database |
| Better Stack Logtail | Cloud Logging |
| PythonAnywhere | Cloud Hosting |
| Git & GitHub | Version Control |
| HTML, CSS | User Interface |

---

## Struktur Project

```
Cloudlogproject/
│
├── app.py
├── database.py
├── logger.py
├── database.db
├── requirements.txt
├── Procfile
├── README.md
├── .env
│
├── templates/
│   ├── login.html
│   └── dashboard.html
│
├── static/
│   └── style.css
│
└── venv/
```

---

##  Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/USERNAME/NAMA_REPOSITORY.git
```

### 2. Masuk ke Folder Project

```bash
cd Cloudlogproject
```

### 3. Buat Virtual Environment

```bash
python -m venv venv
```

### 4. Aktifkan Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux / MacOS

```bash
source venv/bin/activate
```

### 5. Install Dependency

```bash
pip install -r requirements.txt
```

---

##  Konfigurasi Better Stack

Buat file `.env`

```
LOGTAIL_TOKEN=YOUR_LOGTAIL_SOURCE_TOKEN
```

Token diperoleh dari Better Stack Logtail.

---

##  Menjalankan Aplikasi

```bash
python app.py
```

Kemudian buka browser

```
http://127.0.0.1:5000
```

---

##  Deployment

Aplikasi dideploy menggunakan **PythonAnywhere**.

Konfigurasi deployment meliputi:

- Upload Source Code
- Virtual Environment
- Install Dependencies
- Konfigurasi WSGI
- Reload Application

---

## Implementasi Keamanan

Sistem menerapkan beberapa mekanisme keamanan, antara lain:

- User Authentication
- Session Management
- HTTPS (SSL)
- Environment Variable (.env)
- Activity Logging
- Cloud Monitoring
- Backup Source Code menggunakan GitHub

---

##  Pengujian

Pengujian dilakukan terhadap beberapa skenario berikut.

| Pengujian | Status |
|-----------|--------|
| Login Berhasil - Berhasil
| Login Gagal - Berhasil
| Dashboard - Berhasil
| Logout - Berhasil
| Session Authentication - Berhasil
| Activity Logging - Berhasil

Pengujian pada localhost berhasil mengirim log ke Better Stack secara real-time.

Pada deployment menggunakan PythonAnywhere Free ditemukan keterbatasan koneksi keluar (Proxy 403 Forbidden) sehingga pengiriman log ke Better Stack tidak dapat dilakukan. Namun aplikasi tetap berjalan dengan baik dan seluruh aktivitas masih tercatat pada server log PythonAnywhere.

---

##  Screenshot

Tambahkan screenshot berikut pada repository:

- Halaman Login
- Dashboard
- Better Stack Live Tail
- PythonAnywhere
- GitHub Repository

---

##  Pengembang

**Nazwa Azizah Harahap**

Program Studi Sistem Informasi  
Universitas Malikussaleh

---

##  Lisensi

Proyek ini dibuat untuk keperluan pembelajaran dan tugas mata kuliah Cloud Computing / Keamanan Informasi di Universitas Malikussaleh.