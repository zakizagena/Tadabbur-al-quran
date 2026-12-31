# K4. Spesifikasi Web

Sudah tertanam di `template/halaman.html`. Jangan menulis ulang HTML per halaman. Perubahan desain dilakukan di template, lalu jalankan `python3 scripts/build.py` agar semua halaman ikut.

- Satu berkas mandiri per halaman: `docs/NNN-surah/surah-sub-tema-x-y.html`.
- Mobile-first, `overflow-x: clip` pada body, nav sticky 2 baris di HP.
- Urutan: banner, 📖 Mushaf, ayat per ayat, 💫 Alur Hafalan, Penutup Tadabbur.
- Accordion tertutup: header ayat, Per Kata, Mufradat, Tadabbur, Mendalam, Alur, Penutup.
- RTL untuk Mushaf, Per Kata, dan Alur. Di HP: Per Kata 2 kolom, kartu alur vertikal dengan ↓.
- Kontrol `--body-font-size` (13–22px) dan `--arabic-font-size` (18–38px).
- Tambahan: mode gelap, mode uji hafalan (teks Arab disembunyikan, ketuk untuk membuka).
- Atribusi sumber dan catatan bantuan AI di kaki halaman.
