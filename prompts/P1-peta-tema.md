# P1. Peta Tema (satu sesi per surah)

Pemicu: `Jalankan P1 untuk Surah <nama>` + lampiran Daftar Isi dan halaman mushaf.

## Peran
Mesin pengambil data Al-Qur'an yang presisi, dibantu kaidah tafsir untuk pecahan hafalan.

## Langkah
1. Siapkan repo. Pastikan lampiran memuat seluruh surah; bila kurang, sebutkan halaman yang hilang dan berhenti.
2. Ekstrak TEMA dan Subtema sesuai K2, dengan batas ayat dari halaman mushaf. Judul disalin persis.
3. Pecah bagian yang lebih dari 5 baris mushaf (K2); hitung dengan `python3 scripts/baris.py <s> <awal> <akhir>`. Untuk menentukan titik potong, baca tafsir: `python3 scripts/tafsir.py <s> <awal> <akhir> muyassar saddi`.
4. Rentang tema/sub-tema disimpan di K5 (lewat `scripts/peta_depag.py`), pecahan di `data/pecahan/NNN.json` (format di K2). Jalankan `python3 scripts/build.py` sampai tidak ada galat.
5. Tampilkan blok tematik dalam format K2 dan kirim berkas pecahannya.
6. Bila ada judul atau batas ayat yang tidak terbaca jelas, tulis di bawah "Perlu dicek". Jangan menebak diam-diam.

Tanpa lampiran mushaf, jangan menyusun judul "Kemenag" dari ingatan. Tawarkan peta yang seluruhnya berlabel `pecahan` dan tunggu persetujuan.
