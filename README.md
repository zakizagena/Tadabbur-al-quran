# Tadabbur Al-Qur'an

Portal tadabbur dan hafalan: satu halaman per surah, dibagi per tema dan sub-tema.

- Mulai dari [panduan/00-MASTER-DESIGN.md](panduan/00-MASTER-DESIGN.md).
- Rakit portal: `python3 scripts/build.py` (Python 3, tanpa pustaka tambahan).
- Sumber teks dan atribusi: [data/quran/SUMBER.md](data/quran/SUMBER.md).
- `contoh/` hanya untuk uji tampilan; isinya belum ditelaah dan judul temanya bukan judul Kemenag.

## Peta rentang ayat (K5)

Sumber tunggal: [knowledge/K5-peta-daftar-isi.md](knowledge/K5-peta-daftar-isi.md). Jangan mengedit `docs/peta.html`; berkas itu dirakit skrip.

1. Isi rentang di formulir `docs/peta.html`, lalu **Salin perubahan**.
2. Tempel di chat, atau simpan ke berkas lalu jalankan `python3 scripts/peta_depag.py terap ubah.txt`.
3. Bila K5 diedit langsung, jalankan `python3 scripts/peta_depag.py` untuk memeriksa dan merakit ulang.

## K6 (tampilan baca)

[knowledge/K6-peta-daftar-isi-depag.md](knowledge/K6-peta-daftar-isi-depag.md) dirakit otomatis dari K5 setiap kali `scripts/peta_depag.py` dijalankan. Jangan diedit langsung. Setelah berubah, unggah ulang ke Project Knowledge.

Siklus berkala: lihat mushaf terjemahan, isi `docs/peta.html`, **Salin perubahan**, tempel di chat dengan pesan "terapkan dan push".
