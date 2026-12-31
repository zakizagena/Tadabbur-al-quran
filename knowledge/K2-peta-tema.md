# K2. Standar Peta Tema

## Sumber dan hierarki
- Daftar Isi memberi hierarki judul; halaman mushaf memberi batas ayat.
- Judul HURUF KAPITAL SEMUA = TEMA. Judul huruf kecil/Title Case = Subtema di bawah tema di atasnya.
- Abaikan "MUQADDIMAH SURAT" dan "PENUTUP SURAT" kecuali punya cakupan ayat.
- Judul disalin persis; hanya pemenggalan baris (tanda `-`) yang disambung.
- Jangan tampilkan nama berkas, nomor halaman, header/footer.

## Pecahan untuk hafalan
- Subtema (atau tema tanpa subtema) sepanjang ≤10 ayat tidak dipecah.
- Lebih dari 10 ayat dipecah menjadi bagian kira-kira 4–10 ayat.
- Potong pada pergantian topik, khithab, adegan kisah, atau alur argumen, dengan memperhatikan waqaf tamm/kafi. Jangan memotong kalimat yang masih terkait lafazh atau makna, walau bagiannya jadi lebih panjang.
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
