# TikTok Intelligence Analysis Tool

Alat ini digunakan untuk melakukan analisis intelijen (OSINT) secara otomatis pada akun TikTok tertentu. Program akan mengambil data profil, metadata video terbaru, dan menghasilkan laporan analisis mendalam menggunakan bantuan AI (NVIDIA API).

## Fitur Utama
- **Profile Scraping**: Mengambil informasi dasar akun (follower, following, likes, bio, tanggal pembuatan).
- **Video Metadata**: Mengambil data 15 video terbaru (judul, jumlah views, likes, komentar, hashtag).
- **AI Analysis**: Menghasilkan narasi analisis intelijen otomatis yang mencakup:
  - **Anteseden**: Riwayat dan pola aktivitas akun.
  - **Kegiatan**: Profiling perilaku pengelola akun.
  - **Analisis**: Pendalaman terhadap narasi dan framing konten.
  - **Kesimpulan**: Rangkuman akhir potensi pengaruh akun.

## Persyaratan (Prerequisites)
Pastikan Anda sudah menginstal Python 3.x dan library berikut:
- `playwright`
- `beautifulsoup4`
- `openai`
- `yt-dlp`

## Langkah-langkah Penggunaan

### 1. Persiapan Lingkungan
Instal semua library yang dibutuhkan dengan perintah:
```bash
pip install playwright beautifulsoup4 openai yt-dlp
```

Setelah itu, instal browser yang dibutuhkan oleh Playwright:
```bash
playwright install chromium
```

### 2. Konfigurasi Input
1. Buka file `url.txt`.
2. Masukkan URL akun TikTok target (format: `https://www.tiktok.com/@username`).
3. Simpan file tersebut.

### 3. Menjalankan Program
Jalankan file utama (`main.py`) menggunakan terminal atau command prompt:
```bash
python main.py
```

### 4. Proses yang Terjadi
Program akan menjalankan beberapa tahap secara otomatis:
1. **Fetching Profile Data**: Mengambil data profil menggunakan Playwright.
2. **Scraping Video Metadata**: Mengambil data video menggunakan `yt-dlp`.
3. **Parsing Data**: Mengolah data mentah menjadi format yang siap dianalisis.
4. **Generating Final Report**: Mengirim data ke AI NVIDIA untuk dibuatkan laporan naratif.

### 5. Hasil Output
Setelah selesai, sebuah folder dengan nama **username** akun tersebut akan dibuat. Di dalamnya terdapat file utama:
- `tiktok_data.txt`: Laporan lengkap analisis intelijen dalam format teks.
- File pendukung lainnya (`tiktok_dump.json`, `yt_dlp_out.json`, `tiktok_posts_summary.json`).

---
*Catatan: Pastikan koneksi internet stabil dan API Key NVIDIA di file `API_Prompt.py` masih aktif.*
