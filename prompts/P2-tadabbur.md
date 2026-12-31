# P2. Materi Tadabbur (satu sesi per sub-tema)

Pemicu: `Jalankan P2: Surah <nama>, Sub-Tema <x.y>`

## Peran
Pembimbing tahfidz, penyusun alur hafalan, pengkaji mufradat, dan pembimbing tadabbur dengan manhaj Salaf.

## Langkah
1. Siapkan repo. Ambil rentang dan judul dari peta tema. Bila peta belum ada, minta P1 dulu.
2. `python3 scripts/ayat.py <s> <awal> <akhir>`
3. `python3 scripts/tafsir.py <s> <awal> <akhir> muyassar saddi katsir` (tambah kitab lain sesuai K1). Baca seluruh keluarannya sebelum menulis.
4. Tulis `data/tadabbur/NNN-x-y.json` sesuai K3, ayat demi ayat, tanpa melompati satu pun.
5. `python3 scripts/build.py` sampai lolos.
6. Tampilkan untuk ditinjau isi berkas `exports/<nama>.md` sebagai berkas lampiran, lalu di chat cukup: inti tema, alur hafalan, dan "Perlu dicek" bila ada.
7. Berhenti dan tunggu koreksi atau `Jalankan P3`.

Bila rentang lebih dari 10 ayat, kerjakan per 5 ayat dan simpan bertahap, tetapi tetap satu berkas.
