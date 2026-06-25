# SKY - Wordlist Generator Tool v1.0

SKY-Wordlist Generator adalah alat berbasis CLI yang dirancang untuk membuat daftar kata (*wordlist*) secara cepat dan fleksibel menggunakan Python. Alat ini cocok untuk kebutuhan pembuatan daftar kata untuk password, username, email, path, subdomain, dan berbagai pola kata lain yang sering dipakai dalam pengujian atau simulasi.

Alat ini dibuat sederhana, ringan, dan mudah dikembangkan lebih lanjut sesuai kebutuhan pengguna.

## ✨ Fitur Utama

- **Multi-Mode Generator**: Mendukung mode seperti `passwd`, `user`, `email`, `path`, `subdomain`, `common`, `full`, dan `custom`.
- **Realistic Modes**: Tersedia mode tambahan seperti `password_realistic`, `username_realistic`, `email_full`, `company`, dan `mixed_full`.
- **Variasi Kata Luas**: Menghasilkan kombinasi kata, angka, simbol, serta bentuk yang lebih realistis.
- **Output ke File**: Hasil generator dapat langsung disimpan ke file teks `.txt`.
- **Flexible CLI**: Dapat dikontrol lewat argumen terminal dengan mudah.
- **Test Included**: Tersedia test sederhana menggunakan `unittest` untuk memastikan generator tetap berjalan dengan baik.

## 🛠️ Persyaratan & Instalasi

Alat ini membutuhkan Python 3.x. Tidak ada dependency tambahan yang diperlukan untuk menjalankan generator ini.

### Jalankan di Terminal

```bash
python wordlist_generator.py passwd -c 200 -o pass.txt
```

## 🚀 Cara Penggunaan

### 1. Membuat Wordlist Password

```bash
python wordlist_generator.py passwd -c 200 -o pass.txt
```

### 2. Membuat Wordlist User / Username

```bash
python wordlist_generator.py user -c 200 -o users.txt
```

### 3. Membuat Wordlist Email

```bash
python wordlist_generator.py email -c 200 -o emails.txt
```

### 4. Membuat Wordlist Campuran

```bash
python wordlist_generator.py full -c 200 -o full.txt
```

### 5. Membuat Wordlist Custom

```bash
python wordlist_generator.py custom -w alpha beta -c 200 -o custom.txt
```

## 🧪 Pengujian

Untuk menjalankan pengujian:

```bash
python -m unittest discover -s tests -v
```

## 📝 Catatan Edukasi

Alat ini dibuat untuk tujuan pembelajaran, edukasi, dan pengembangan proyek pribadi. Penggunaan alat ini sepenuhnya menjadi tanggung jawab pengguna.

---

## 💙 Penutup & Dukungan

Terima kasih telah menggunakan alat **SKY-Wordlist Generator**. Jika proyek ini membantu, jangan lupa untuk memberikan dukungan dengan memberi bintang pada repository ini. Tetap semangat belajar dan terus berkembang! 🚀🔥

*Happy Coding & Stay Safe!* 🌤️💻✨
