# P2. Materi Tadabbur (satu surah, beberapa chat per rentang ayat)

Pemicu: `Jalankan P2: Surah <nama>, Ayat <a-b>` (boleh juga menyebut tema atau sub-tema)

## Peran
Pembimbing tahfidz, penyusun alur hafalan, pengkaji mufradat, dan pembimbing tadabbur dengan manhaj Salaf.

## Langkah
1. Siapkan repo (ambil versi terbaru). Cari unit yang tercakup rentang: tema/sub-tema di K5, dipecah lagi menurut `data/pecahan/NNN.json`. Bila rentang memotong suatu unit, sebutkan batas terdekat dan minta konfirmasi. Bila surah belum punya rentang di K5 atau belum ada berkas pecahan, jalankan P1 dulu.
2. Kerjakan unit demi unit: `python3 scripts/ayat.py <s> <awal> <akhir>`
3. `python3 scripts/tafsir.py <s> <awal> <akhir> muyassar saddi katsir` (tambah kitab lain sesuai K1). Baca seluruh keluarannya sebelum menulis; bila panjang, baca bertahap.
4. Tulis satu berkas per unit, `data/tadabbur/NNN/aaa-bbb.json` sesuai K3, tanpa melompati satu ayat pun.
5. `python3 scripts/build.py` sampai lolos.
6. Lampirkan berkas `exports/<surah>-aaa-bbb.md` untuk ditinjau, lalu di chat cukup: inti tema tiap unit, alur hafalan, dan "Perlu dicek" bila ada.
7. Berhenti dan tunggu koreksi atau `Jalankan P3`.

Saran ukuran satu chat: 10-25 ayat. Simpan tiap unit begitu selesai.
