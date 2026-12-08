# Aplikasi Ujian Hidup Iwansyah

Aplikasi ujian online berbasis Google Colab dengan SQLite, antarmuka responsif, timer, deteksi perpindahan tab, dashboard admin, dan ekspor Excel.

## Cara menjalankan

1. Buka repository ini di Google Colab.
2. Buat atau buka notebook `aplikasi_ujian.ipynb`.
3. Jalankan sel kode dari `app.py` atau salin isinya ke sel pertama Colab.
4. Jalankan sel yang memanggil `display(Javascript(...))` untuk menampilkan antarmuka.

> Catatan: aplikasi menggunakan `google.colab.output.register_callback`, sehingga berfungsi paling baik di Google Colab dan bukan sebagai halaman statis GitHub Pages.
