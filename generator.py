import tkinter as tk
from tkinter import messagebox
import qrcode
import os

def generate_qr():
    id_siswa = ent_id.get()
    nama = ent_nama.get()
    absen = ent_absen.get()
    kelas = ent_kelas.get()

    if not (id_siswa and nama and absen and kelas):
        messagebox.showwarning("Peringatan", "Isi semua data dulu, Rayan!")
        return

    # Gabungkan data jadi satu string (format CSV sederhana)
    data_gabung = f"{id_siswa}|{nama}|{absen}|{kelas}"
    
    # Buat QR Code
    qr = qrcode.make(data_gabung)
    
    # Simpan folder 'Data_QR' jika belum ada
    if not os.path.exists("Data_QR"):
        os.makedirs("Data_QR")
        
    filename = f"Data_QR/{id_siswa}_{nama}.png"
    qr.save(filename)
    
    messagebox.showinfo("Sukses", f"QR Code berhasil dibuat!\nCek folder: {filename}")

# --- UI SETTINGS ---
root = tk.Tk()
root.title("Absen-Siswa: QR Generator")
root.geometry("350x400")

tk.Label(root, text="GENERATE QR SISWA", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="ID Siswa (NIM):").pack()
ent_id = tk.Entry(root); ent_id.pack(pady=5)

tk.Label(root, text="Nama Lengkap:").pack()
ent_nama = tk.Entry(root); ent_nama.pack(pady=5)

tk.Label(root, text="Nomor Urut:").pack()
ent_absen = tk.Entry(root); ent_absen.pack(pady=5)

tk.Label(root, text="Kelas:").pack()
ent_kelas = tk.Entry(root); ent_kelas.pack(pady=5)

tk.Button(root, text="Generate QR Code", command=generate_qr, bg="#27ae60", fg="white").pack(pady=20)

root.mainloop()