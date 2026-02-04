# 📝 Aplikasi To-Do List

Aplikasi sederhana untuk mengelola daftar tugas dengan fitur lengkap untuk tracking pekerjaan sekolah atau pekerjaan kantor.

## ✨ Fitur Utama

1. **➕ Tambah Tugas Baru** - Menambahkan tugas dengan:
   - Nama tugas
   - Mata pelajaran/kategori
   - Deadline (format: YYYY-MM-DD)

2. **📋 Tampil Semua Tugas** - Menampilkan daftar tugas yang diurutkan berdasarkan deadline

3. **❌ Hapus Tugas** - Menghapus tugas berdasarkan ID

4. **✅ Tandai Tugas Selesai** - Mengubah status tugas menjadi "Selesai"

5. **🔍 Cari Tugas** - Mencari tugas berdasarkan nama atau mata pelajaran

## 📊 Data yang Disimpan

Setiap tugas menyimpan informasi berikut:
- **ID**: Identitas unik tugas
- **Nama Tugas**: Deskripsi tugas
- **Mata Pelajaran**: Subjek/kategori tugas
- **Deadline**: Tanggal jatuh tempo (YYYY-MM-DD)
- **Status**: Belum Selesai / Selesai
- **Dibuat**: Waktu pembuatan tugas

Data disimpan dalam file `tasks.json` sehingga tidak hilang ketika program ditutup.

## 🚀 Cara Menggunakan

1. Jalankan program:
```bash
python3 todolist.py
```

2. Pilih menu dari opsi yang tersedia:
   - Ketik angka 1-6 sesuai pilihan menu
   - Ikuti instruksi yang diberikan

3. Format Deadline:
   - Gunakan format: `YYYY-MM-DD` (contoh: `2026-02-28`)

## 📝 Contoh Penggunaan

### Menambah Tugas:
```
Masukkan nama tugas: Buat laporan matematika
Masukkan mata pelajaran: Matematika
Masukkan deadline (format: YYYY-MM-DD): 2026-02-28
```

### Menampil Tugas:
```
1. ID: 1
   Nama Tugas: Buat laporan matematika
   Mata Pelajaran: Matematika
   Deadline: 2026-02-28
   Status: Belum Selesai
   Dibuat: 2026-02-03 10:30:45
```

## 📁 File & Struktur

- `todolist.py` - File aplikasi utama
- `tasks.json` - File penyimpanan data tugas (dibuat otomatis)
- `README.md` - Dokumentasi

## 🔧 Persyaratan

- Python 3.6 atau lebih baru
- Tidak memerlukan library eksternal (hanya menggunakan library bawaan Python)

## 💡 Tips

- Tugas akan ditampilkan otomatis diurutkan berdasarkan deadline (yang paling mendekat di atas)
- Gunakan ID tugas untuk menghapus atau menandai tugas selesai
- Pencarian tidak case-sensitive, jadi Anda bisa mengetik dengan huruf besar atau kecil