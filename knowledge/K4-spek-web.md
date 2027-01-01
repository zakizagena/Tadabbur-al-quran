# K4. Spesifikasi Web

Sudah tertanam di `template/halaman.html`. Jangan menulis ulang HTML per halaman. Perubahan desain dilakukan di template, lalu jalankan `python3 scripts/build.py` agar semua halaman ikut.

- Satu berkas mandiri per surah: `docs/NNN-surah/index.html` (atau `part-N.html` bila `data/bagian.json` memecahnya).
- Mobile-first, `overflow-x: clip` pada body, nav sticky 2 baris di HP: kontrol, lalu lompat ayat, Daftar, dan tombol tema.
- Urutan: banner, Daftar Tema, lalu per tema dan per unit: judul, 📖 Mushaf, ayat per ayat, 💫 Alur Hafalan, Penutup Tadabbur.
- Accordion tertutup: Daftar Tema per tema, header ayat, Per Kata, Mufradat, Tadabbur, Mendalam, Alur, Penutup.
- Isi ayat, alur, dan penutup baru dibuat saat accordion dibuka (ringan di HP).
- Unit tanpa materi tampil "belum tersedia". Judul pecahan diberi label "pecahan".
- RTL untuk Mushaf, Per Kata, dan Alur. Di HP: Per Kata 2 kolom, kartu alur vertikal dengan ↓.
- Kontrol `--body-font-size` (13–22px) dan `--arabic-font-size` (18–38px).
- Tambahan: mode gelap, mode uji hafalan (teks Arab disembunyikan, ketuk untuk membuka).
- Atribusi sumber dan catatan bantuan AI di kaki halaman.
