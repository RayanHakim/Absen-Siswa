# 🏫 Absen-Siswa: QR-Based Attendance System

**Absen-Siswa** adalah sistem manajemen absensi digital yang efisien menggunakan teknologi QR Code. Proyek ini terdiri dari dua modul utama: generator identitas siswa dan pemindai (*scanner*) berbasis Computer Vision yang otomatis mencatat kehadiran ke dalam format Microsoft Excel.

## 🌟 Fitur Utama

* **QR Identity Generator:** Antarmuka GUI (Tkinter) untuk menginput data siswa dan menghasilkan QR Code unik.
* **Live Computer Vision Scanner:** Menggunakan OpenCV untuk mendeteksi dan men-decode QR Code secara real-time melalui Webcam.
* **Automated Excel Logging:** Integrasi dengan library Pandas untuk pencatatan data kehadiran (Nama, ID, Waktu) secara otomatis tanpa input manual.
* **Anti-Duplicate System:** Mencegah pencatatan ganda dalam satu sesi pemindaian yang sama.

## 🛠️ Arsitektur Sistem

Sistem ini bekerja dengan cara menggabungkan metadata siswa menjadi satu *string* terenkripsi dalam QR Code, yang kemudian dipecah kembali oleh scanner untuk kebutuhan database.



## 📦 Kebutuhan Library

Pastikan Anda telah menginstal dependensi berikut sebelum menjalankan program:

```bash
pip install opencv-python pyzbar qrcode pillow pandas openpyxl
