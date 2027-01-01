# K4. Spesifikasi Web

Sudah tertanam di `template/halaman.html`. Jangan menulis ulang HTML per halaman. Perubahan desain dilakukan di template, lalu jalankan `python3 scripts/build.py` agar semua halaman ikut.

- Satu berkas mandiri per surah: `docs/NNN-surah/index.html` (atau `part-N.html` bila `data/bagian.json` memecahnya).
- Mobile-first, `overflow-x: clip` pada body, nav sticky 2 baris di HP: kontrol, lalu lompat ayat, Daftar, dan tombol tema.
- Halaman depan (`#beranda`): judul surah, kemajuan hafalan, tombol lanjutkan, cari tema, kartu per tema utama.
- Tiap tema utama tampil sebagai halaman sendiri (`#t-0`, `#t-1`, …) di berkas yang sama; hanya tema yang dibuka yang dirender.
- Di halaman tema, per unit: judul, 📖 Mushaf, ayat per ayat, 💫 Alur Hafalan, 🧩 Latih Urutan, Penutup Tadabbur, tombol tandai hafal.
- Tanda hafal dan posisi terakhir disimpan di peramban pembaca (localStorage).
- Accordion tertutup: bagian hafalan di kartu tema, header ayat, Per Kata, Mufradat, Tadabbur, Mendalam, Alur, Penutup.
- Isi ayat, alur, dan penutup baru dibuat saat accordion dibuka (ringan di HP).
- Unit tanpa materi tampil "belum tersedia". Judul pecahan diberi label "pecahan".
- RTL untuk Mushaf, Per Kata, dan Alur. Di HP: Per Kata 2 kolom, kartu alur vertikal dengan ↓.
- Kontrol `--body-font-size` (13–22px) dan `--arabic-font-size` (18–38px).
- Tambahan: mode gelap, mode uji hafalan (teks Arab disembunyikan, ketuk untuk membuka).
- Atribusi sumber dan catatan bantuan AI di kaki halaman.
