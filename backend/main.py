# main.py
from database import DatabaseManager
from logic import validate_date


def show_menu():
    """Menampilkan menu CLI"""
    print("\n=== 7-Day To-Do List ===")
    print("1. Tambah Task")
    print("2. Lihat Semua Task")
    print("3. Hapus Task")
    print("4. Keluar")


def add_task(db):
    """Handle tambah task"""
    title = input("Judul: ")
    description = input("Deskripsi: ")
    due_date_input = input("Tanggal (YYYY-MM-DD): ")

    valid, result = validate_date(due_date_input)
    if not valid:
        print(f"[ERROR] {result}")
        return

    db.insert_task(title, description, result)


def view_tasks(db):
    """Menampilkan semua task"""
    tasks = db.fetch_tasks()

    if not tasks:
        print("[INFO] Tidak ada task.")
        return

    print("\n=== Daftar Task ===")
    for task in tasks:
        print(f"""
ID          : {task[0]}
Judul       : {task[1]}
Deskripsi   : {task[2]}
Deadline    : {task[3]}
-----------------------------""")


def delete_task(db):
    """Handle hapus task"""
    try:
        task_id = int(input("Masukkan ID task yang ingin dihapus: "))
        db.delete_task(task_id)
    except ValueError:
        print("[ERROR] ID harus berupa angka.")


def main():
    """Entry point aplikasi"""
    db = DatabaseManager()

    while True:
        show_menu()
        choice = input("Pilih menu: ")

        if choice == "1":
            add_task(db)
        elif choice == "2":
            view_tasks(db)
        elif choice == "3":
            delete_task(db)
        elif choice == "4":
            print("Keluar dari aplikasi...")
            db.close()
            break
        else:
            print("[ERROR] Pilihan tidak valid.")


if __name__ == "__main__":
    main()