# K2. Standar Peta Tema

## Sumber dan hierarki
- Daftar Isi memberi hierarki judul; halaman mushaf memberi batas ayat.
- Judul HURUF KAPITAL SEMUA = TEMA. Judul huruf kecil/Title Case = Subtema di bawah tema di atasnya.
- Abaikan "MUQADDIMAH SURAT" dan "PENUTUP SURAT" kecuali punya cakupan ayat.
- Judul disalin persis; hanya pemenggalan baris (tanda `-`) yang disambung.
- Jangan tampilkan nama berkas, nomor halaman, header/footer.

## Pecahan untuk hafalan
- Ukuran pecahan dihitung dari **baris mushaf Utsmani Madinah 15 baris** (acuan hafalan), bukan jumlah ayat.
- Hitung dengan `python3 scripts/baris.py <s> <awal> <akhir>`. Hasilnya perkiraan (tandai "±"); kasus yang mendekati 5 baris dicek di mushaf.
- Subtema (atau tema tanpa subtema) sepanjang ≤5 baris tidak dipecah.
- Lebih dari 5 baris dipecah menjadi bagian maksimal 5 baris (idealnya 3–5), selalu pada batas ayat.
- Potong pada pergantian topik, khithab, adegan kisah, atau alur argumen, dengan memperhatikan waqaf tamm/kafi.
- Keutuhan makna didahulukan daripada batas 5 baris. Jangan memotong ayat, atau kalimat yang masih terkait lafazh atau makna.
- Bagian yang terpaksa lebih dari 5 baris diberi alasan di "Perlu dicek".
- Berlaku untuk peta baru. Rentang yang sudah ada di peta tidak diubah.
- Judul pecahan: Title Case (kata hubung dan depan huruf kecil), bahasa baku, bergaya Kemenag.
- Nomor sub `x.y` berurutan dalam tema x. Setiap tema punya minimal satu sub.

## Format tampilan
```
**🟣 [NO SURAH] ➲ BLOCK TEMATIK SURAH [NAMA] Ayat [XX - YY]**
***|Sesuai Pembagian Tematik Al Quran & Terjemahan KEMENAG RI|***

🔹 TEMA 1 : Ayat xx–yy (n) ➥ JUDUL
   🔸 Sub-Tema 1.1 : Ayat xx–yy (n) ➥ Judul
   🔸 Sub-Tema 1.2 : Ayat xx–yy (n) ➥ Judul ✂️
---
✂️ = pecahan tambahan untuk hafalan, bukan judul mushaf.
```

## Format data `data/peta/NNN.json`
```json
{"surah": 55, "nama": "AR-RAHMAN", "edisi": "isi edisi mushaf yang dilampirkan",
 "tema": [{"no": 1, "judul": "…", "dari": 1, "sampai": 13,
   "sub": [{"no": "1.1", "judul": "…", "dari": 1, "sampai": 4, "asal": "kemenag"}]}]}
```
`asal` bernilai `kemenag` atau `pecahan`. Peta harus mencakup seluruh ayat surah dari 1 sampai terakhir.
