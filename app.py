import os
import psycopg2
from flask import Flask

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_NAME = os.environ.get("DB_NAME", "lks_db")
DB_USER = os.environ.get("DB_USER", "postgres")
DB_PASS = os.environ.get("DB_PASS", "password123")

@app.route('/')
def index():
    return """
    <h1>Halo LKS Jakarta!</h1>
    <p>Jika Anda melihat pesan ini, berarti EC2 berhasil mengunduh kode dari GitHub ke dalam EFS dan Flask berjalan sukses!</p>
    <br>
    <a href="/db-test">Klik di sini untuk test koneksi ke PostgreSQL</a>
    """

@app.route('/db-test')
def test_db_connection():
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )
        conn.close()
        return "<h2 style='color: green;'>Koneksi ke Database PostgreSQL BERHASIL!</h2>"
    except Exception as e:
        return f"<h2 style='color: red;'>Koneksi Database GAGAL:</h2><p>{str(e)}</p><p><i>Cek kembali konfigurasi RDS dan Security Group Anda.</i></p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)