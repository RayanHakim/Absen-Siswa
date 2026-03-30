import cv2
import pandas as pd
from pyzbar import pyzbar
from datetime import datetime
import os

def simpan_ke_excel(data_list):
    file_name = "rekap_absen.xlsx"
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    new_data = {
        "Waktu Hadir": [waktu_sekarang],
        "ID": [data_list[0]],
        "Nama": [data_list[1]],
        "No Urut": [data_list[2]],
        "Kelas": [data_list[3]]
    }
    df_new = pd.DataFrame(new_data)

    if not os.path.isfile(file_name):
        df_new.to_excel(file_name, index=False)
    else:
        with pd.ExcelWriter(file_name, mode='a', engine='openpyxl', if_sheet_exists='overlay') as writer:
            existing_df = pd.read_excel(file_name)
            df_final = pd.concat([existing_df, df_new], ignore_index=True)
            df_final.to_excel(file_name, index=False)
    
    print(f"✅ Absen Tercatat: {data_list[1]}")

def start_scanner():
    cap = cv2.VideoCapture(0)
    window_name = "Laptop Scanner - Absen Siswa"
    cv2.namedWindow(window_name) # Beri nama jendela secara eksplisit
    
    print("📷 Scanner Aktif...")
    print("💡 Petunjuk: Tekan 'q' atau klik silang (X) pada jendela untuk keluar.")
    
    sudah_absen = set() 

    while True:
        ret, frame = cap.read()
        if not ret: break

        for barcode in pyzbar.decode(frame):
            data_raw = barcode.data.decode("utf-8")
            if data_raw not in sudah_absen:
                info_siswa = data_raw.split("|")
                if len(info_siswa) == 4:
                    simpan_ke_excel(info_siswa)
                    sudah_absen.add(data_raw)
            
            (x, y, w, h) = barcode.rect
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.imshow(window_name, frame)

        # Logika Keluar: 
        # 1. Tekan tombol 'q'
        # 2. ATAU klik tanda silang (X) pada jendela (getWindowProperty == -1)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
            break

    # Penting: Matikan kamera dan tutup semua jendela saat loop berhenti
    print("👋 Mematikan sistem scanner...")
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_scanner()