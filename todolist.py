import json
import os
from datetime import datetime

# File untuk menyimpan data tugas
DATA_FILE = "tasks.json"

def load_tasks():
    """Memuat data tugas dari file JSON"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_tasks(tasks):
    """Menyimpan data tugas ke file JSON"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def add_task():
    """Menambahkan tugas baru"""
    print("\n" + "="*50)
    print("TAMBAH TUGAS BARU")
    print("="*50)
    
    tasks = load_tasks()
    
    nama_tugas = input("Masukkan nama tugas: ").strip()
    if not nama_tugas:
        print("❌ Nama tugas tidak boleh kosong!")
        return
    
    mata_pelajaran = input("Masukkan mata pelajaran: ").strip()
    if not mata_pelajaran:
        print("❌ Mata pelajaran tidak boleh kosong!")
        return
    
    deadline = input("Masukkan deadline (format: YYYY-MM-DD): ").strip()
    if not deadline:
        print("❌ Deadline tidak boleh kosong!")
        return
    
    # Validasi format tanggal
    try:
        datetime.strptime(deadline, '%Y-%m-%d')
    except ValueError:
        print("❌ Format tanggal salah! Gunakan format YYYY-MM-DD")
        return
    
    # Tambahkan tugas baru
    task = {
        "id": len(tasks) + 1,
        "nama": nama_tugas,
        "mata_pelajaran": mata_pelajaran,
        "deadline": deadline,
        "dibuat": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        "status": "Belum Selesai"
    }
    
    tasks.append(task)
    save_tasks(tasks)
    print("\n✅ Tugas berhasil ditambahkan!")

def display_tasks():
    """Menampilkan semua tugas"""
    tasks = load_tasks()
    
    if not tasks:
        print("\n" + "="*50)
        print("DAFTAR TUGAS")
        print("="*50)
        print("📭 Tidak ada tugas. Mulai tambahkan tugas baru!")
        return
    
    print("\n" + "="*50)
    print("DAFTAR TUGAS")
    print("="*50)
    
    # Urutkan berdasarkan deadline
    tasks_sorted = sorted(tasks, key=lambda x: x['deadline'])
    
    for i, task in enumerate(tasks_sorted, 1):
        print(f"\n{i}. ID: {task['id']}")
        print(f"   Nama Tugas: {task['nama']}")
        print(f"   Mata Pelajaran: {task['mata_pelajaran']}")
        print(f"   Deadline: {task['deadline']}")
        print(f"   Status: {task['status']}")
        print(f"   Dibuat: {task['dibuat']}")

def delete_task():
    """Menghapus tugas"""
    tasks = load_tasks()
    
    if not tasks:
        print("\n" + "="*50)
        print("HAPUS TUGAS")
        print("="*50)
        print("📭 Tidak ada tugas untuk dihapus!")
        return
    
    display_tasks()
    
    print("\n" + "="*50)
    print("HAPUS TUGAS")
    print("="*50)
    
    try:
        task_id = int(input("\nMasukkan ID tugas yang ingin dihapus: "))
        
        task_found = False
        for task in tasks:
            if task['id'] == task_id:
                task_found = True
                tasks.remove(task)
                save_tasks(tasks)
                print(f"✅ Tugas '{task['nama']}' berhasil dihapus!")
                break
        
        if not task_found:
            print("❌ Tugas dengan ID tersebut tidak ditemukan!")
    
    except ValueError:
        print("❌ ID harus berupa angka!")

def mark_complete():
    """Menandai tugas sebagai selesai"""
    tasks = load_tasks()
    
    if not tasks:
        print("\n" + "="*50)
        print("TANDAI TUGAS SELESAI")
        print("="*50)
        print("📭 Tidak ada tugas!")
        return
    
    display_tasks()
    
    print("\n" + "="*50)
    print("TANDAI TUGAS SELESAI")
    print("="*50)
    
    try:
        task_id = int(input("\nMasukkan ID tugas yang sudah selesai: "))
        
        task_found = False
        for task in tasks:
            if task['id'] == task_id:
                task_found = True
                task['status'] = "Selesai"
                save_tasks(tasks)
                print(f"✅ Tugas '{task['nama']}' ditandai selesai!")
                break
        
        if not task_found:
            print("❌ Tugas dengan ID tersebut tidak ditemukan!")
    
    except ValueError:
        print("❌ ID harus berupa angka!")

def search_task():
    """Mencari tugas berdasarkan nama atau mata pelajaran"""
    tasks = load_tasks()
    
    if not tasks:
        print("\n" + "="*50)
        print("CARI TUGAS")
        print("="*50)
        print("📭 Tidak ada tugas!")
        return
    
    print("\n" + "="*50)
    print("CARI TUGAS")
    print("="*50)
    keyword = input("Masukkan nama tugas atau mata pelajaran: ").lower().strip()
    
    results = []
    for task in tasks:
        if keyword in task['nama'].lower() or keyword in task['mata_pelajaran'].lower():
            results.append(task)
    
    if not results:
        print(f"❌ Tidak ada tugas yang cocok dengan '{keyword}'")
        return
    
    print(f"\n📋 Hasil pencarian untuk '{keyword}':")
    for i, task in enumerate(results, 1):
        print(f"\n{i}. ID: {task['id']}")
        print(f"   Nama Tugas: {task['nama']}")
        print(f"   Mata Pelajaran: {task['mata_pelajaran']}")
        print(f"   Deadline: {task['deadline']}")
        print(f"   Status: {task['status']}")

def show_menu():
    """Menampilkan menu utama"""
    print("\n" + "="*50)
    print("📝 APLIKASI TO-DO LIST")
    print("="*50)
    print("1. ➕ Tambah Tugas")
    print("2. 📋 Tampil Semua Tugas")
    print("3. ❌ Hapus Tugas")
    print("4. ✅ Tandai Tugas Selesai")
    print("5. 🔍 Cari Tugas")
    print("6. 🚪 Keluar")
    print("="*50)

def main():
    """Fungsi utama"""
    while True:
        show_menu()
        choice = input("Pilih menu (1-6): ").strip()
        
        if choice == '1':
            add_task()
        elif choice == '2':
            display_tasks()
        elif choice == '3':
            delete_task()
        elif choice == '4':
            mark_complete()
        elif choice == '5':
            search_task()
        elif choice == '6':
            print("\n👋 Terima kasih telah menggunakan aplikasi To-Do List!")
            break
        else:
            print("❌ Pilihan tidak valid! Silakan coba lagi.")

if __name__ == "__main__":
    main()
