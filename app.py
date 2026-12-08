import sqlite3
import pandas as pd
from google.colab import output, files

DB_NAME = 'ujian_sekolah.db'


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS hasil_ujian (
            nis TEXT PRIMARY KEY,
            nama TEXT,
            kelas TEXT,
            status TEXT,
            pindah_tab INTEGER,
            nilai TEXT
        )
    ''')
    siswa_awal = [
        ('12001', 'Nurul', 'XII IPA 1', 'Belum Ujian', 0, '-'),
        ('12002', 'Hanina', 'XII IPA 1', 'Belum Ujian', 0, '-'),
        ('12003', 'Ubaid', 'XII IPA 2', 'Belum Ujian', 0, '-'),
        ('12004', 'Wafa', 'XII IPS 1', 'Belum Ujian', 0, '-'),
        ('12005', 'Rizki', 'XII IPS 2', 'Belum Ujian', 0, '-')
    ]
    cursor.executemany('''
        INSERT OR IGNORE INTO hasil_ujian
        (nis, nama, kelas, status, pindah_tab, nilai)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', siswa_awal)
    conn.commit()
    conn.close()


def simpan_nilai_ke_db(nis, nama, kelas, tab_changes, score):
    conn = sqlite3.connect(DB_NAME)
    conn.execute('''
        UPDATE hasil_ujian
        SET status = 'Sudah Selesai', pindah_tab = ?, nilai = ?
        WHERE nis = ?
    ''', (int(tab_changes), str(score), nis))
    conn.commit()
    conn.close()
    return 'Success'


def dapatkan_data_db():
    conn = sqlite3.connect(DB_NAME)
    rows = conn.execute(
        'SELECT nis, nama, kelas, status, pindah_tab, nilai FROM hasil_ujian'
    ).fetchall()
    conn.close()
    return [
        {
            'nis': r[0],
            'name': r[1],
            'class': r[2],
            'status': r[3],
            'tabChanges': r[4],
            'score': r[5]
        }
        for r in rows
    ]


def ekspor_ke_excel():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query('''
        SELECT nis AS 'NIS', nama AS 'Nama Siswa', kelas AS 'Kelas',
               status AS 'Status', pindah_tab AS 'Pelanggaran Pindah Tab',
               nilai AS 'Nilai Akhir'
        FROM hasil_ujian
    ''', conn)
    conn.close()
    filename = 'rekap_nilai_ujian.xlsx'
    df.to_excel(filename, index=False)
    files.download(filename)
    return 'Downloaded'


init_db()
output.register_callback('notebook.simpan_nilai_ke_db', simpan_nilai_ke_db)
output.register_callback('notebook.dapatkan_data_db', dapatkan_data_db)
output.register_callback('notebook.ekspor_ke_excel', ekspor_ke_excel)
