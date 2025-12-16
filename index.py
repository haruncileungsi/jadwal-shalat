# TUGAS SEMESTER 1 - PYTHON FUNDAMENTAL
# Program: Jadwal Sholat dengan Aladhan API
# Fitur: Input nama kota dari user untuk menampilkan jadwal sholat hari ini.

import requests
from datetime import datetime

# --- FUNGSI UNTUK MENGAMBIL DATA JADWAL SHOLAT ---
def get_prayer_times(city, country="Indonesia"):
    """
    Mengambil data jadwal sholat dari Aladhan API untuk kota tertentu.
    Args:
        city (str): Nama kota.
        country (str): Nama negara (default: Indonesia).
    Returns:
        dict: Dictionary berisi data jadwal sholat dan tanggal jika berhasil, None jika gagal.
    """
    print(f"\nMengambil jadwal sholat untuk {city}, {country}...")
    # Endpoint API dengan parameter kota dan negara
    # method=20 adalah metode perhitungan Kementerian Agama Republik Indonesia
    url = f"https://api.aladhan.com/v1/timingsByCity?city={city}&country={country}&method=20"
    
    try:
        response = requests.get(url)
        response.raise_for_status()  # Akan memunculkan error jika status bukan 200 OK
        data = response.json()
        
        # Cek jika API mengembalikan data yang valid
        if data.get("code") == 200:
            print("Data berhasil diambil!")
            return data['data']
        else:
            print(f"Error dari API: {data.get('data', 'Data tidak ditemukan')}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Terjadi kesalahan saat menghubungi API: {e}")
        return None

# --- FUNGSI UNTUK MENAMPILKAN JADWAL SHOLAT ---
def display_schedule(schedule_data, city):
    """
    Menampilkan jadwal sholat ke layar terminal dengan format yang rapi.
    Args:
        schedule_data (dict): Dictionary data jadwal dari API.
        city (str): Nama kota untuk ditampilkan di header.
    """
    if not schedule_data:
        print("Tidak ada jadwal yang bisa ditampilkan.")
        return

    # Mengambil data dari dictionary
    timings = schedule_data.get('timings', {})
    date_info = schedule_data.get('date', {})
    hijri_date = date_info.get('hijri', {})
    gregorian_date = date_info.get('gregorian', {})

    # Menampilkan header
    print("="*50)
    print(f"     JADWAL SHOLAT HARI INI")
    print(f"        Kota: {city.capitalize()}")
    print("="*50)

    # Menampilkan tanggal
    print(f"Tanggal Masehi: {gregorian_date.get('weekday', {}).get('en', 'N/A')}, {gregorian_date.get('day', 'N/A')} {gregorian_date.get('month', {}).get('en', 'N/A')} {gregorian_date.get('year', 'N/A')}")
    print(f"Tanggal Hijriah: {hijri_date.get('day', 'N/A')} {hijri_date.get('month', {}).get('en', 'N/A')} {hijri_date.get('year', 'N/A')} H")
    print("-"*50)

    # Menampilkan jadwal sholat
    # Menggunakan .get() dengan nilai default untuk menghindari error jika key tidak ada
    print(f"{'Imsak':<10} : {timings.get('Imsak', 'N/A')}")
    print(f"{'Subuh':<10} : {timings.get('Fajr', 'N/A')}")
    print(f"{'Syuruq':<10} : {timings.get('Sunrise', 'N/A')}")
    print(f"{'Dzuhur':<10} : {timings.get('Dhuhr', 'N/A')}")
    print(f"{'Ashar':<10} : {timings.get('Asr', 'N/A')}")
    print(f"{'Maghrib':<10} : {timings.get('Maghrib', 'N/A')}")
    print(f"{'Isya':<10} : {timings.get('Isha', 'N/A')}")
    print("="*50)


# --- MENU UTAMA PROGRAM ---
def main():
    """
    Fungsi utama yang menjalankan loop program.
    """
    print("Selamat datang di Program Jadwal Sholat")
    print("=======================================")
    
    while True:
        # --- FITUR TAMBAHAN: INPUT DARI PENGGUNA ---
        city_name = input("Masukkan nama kota (ketik 'keluar' untuk berhenti): ").strip()
        
        if city_name.lower() == 'keluar':
            print("Terima kasih, sampai jumpa!")
            break
        
        if not city_name:
            print("Input tidak boleh kosong. Silakan coba lagi.")
            continue
            
        # Mengambil data berdasarkan input user
        prayer_schedule = get_prayer_times(city_name)
        
        # Menampilkan hasilnya
        display_schedule(prayer_schedule, city_name)

# --- EKSEKUSI PROGRAM UTAMA ---
if __name__ == "__main__":
    main()
