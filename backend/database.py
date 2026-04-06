# database.py
import psycopg2
from psycopg2 import sql
from config import DB_CONFIG


class DatabaseManager:
    """Class untuk menangani semua operasi database"""

    def __init__(self):
        """Inisialisasi koneksi database"""
        try:
            self.conn = psycopg2.connect(**DB_CONFIG)
            self.cursor = self.conn.cursor()
            self.create_table()
        except Exception as e:
            print(f"[ERROR] Gagal koneksi database: {e}")
            exit()

    def create_table(self):
        """Membuat tabel jika belum ada"""
        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS todos (
                    id SERIAL PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    description TEXT,
                    due_date DATE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            self.conn.commit()
        except Exception as e:
            print(f"[ERROR] Gagal membuat tabel: {e}")

    def insert_task(self, title, description, due_date):
        """Menambahkan task baru"""
        try:
            query = """
                INSERT INTO todos (title, description, due_date)
                VALUES (%s, %s, %s);
            """
            self.cursor.execute(query, (title, description, due_date))
            self.conn.commit()
            print("[SUCCESS] Task berhasil ditambahkan.")
        except Exception as e:
            print(f"[ERROR] Gagal insert task: {e}")

    def fetch_tasks(self):
        """Mengambil semua task"""
        try:
            self.cursor.execute("SELECT id, title, description, due_date FROM todos ORDER BY due_date;")
            return self.cursor.fetchall()
        except Exception as e:
            print(f"[ERROR] Gagal fetch data: {e}")
            return []

    def delete_task(self, task_id):
        """Menghapus task berdasarkan ID"""
        try:
            self.cursor.execute("DELETE FROM todos WHERE id = %s;", (task_id,))
            self.conn.commit()
            if self.cursor.rowcount > 0:
                print("[SUCCESS] Task berhasil dihapus.")
            else:
                print("[INFO] Task tidak ditemukan.")
        except Exception as e:
            print(f"[ERROR] Gagal delete task: {e}")

    def close(self):
        """Menutup koneksi database"""
        self.cursor.close()
        self.conn.close()