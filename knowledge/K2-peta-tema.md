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
- Tanda waqaf di Mushaf Al-Madinah (lihat K7): م (waqaf lazim), قلى (boleh, waqaf lebih utama), ج (boleh, sama kuat), صلى (boleh, washal lebih utama), ∴ (berhenti di salah satu dari dua tempat). Tamm/kafi adalah kategori ilmu waqaf, bukan tanda di mushaf.
- Keutuhan makna didahulukan daripada batas 5 baris. Jangan memotong ayat, atau kalimat yang masih terkait lafazh atau makna.
- Bagian yang terpaksa lebih dari 5 baris diberi alasan di "Perlu dicek".
- Berlaku untuk peta baru. Rentang yang sudah ada di peta tidak diubah.
- Judul pecahan: Title Case (kata hubung dan depan huruf kecil), bahasa baku, bergaya Kemenag.

## Penyimpanan
- Tema dan sub-tema: K5 (`knowledge/K5-peta-daftar-isi.md`). Entri tanpa `{hlm}` adalah pecahan.
- Pecahan di bawah sub-tema K5: `data/pecahan/NNN.json`, harus menutup seluruh rentang sub-tema induk tanpa celah. K5 tidak diubah.

```json
{"surah": 18, "status": "usulan", "pecah": {
  "018.04": [[27, 28, "Judul Pecahan"], [29, 29, "…"], [30, 31, "…"]]
}}
```
Ganti `status` menjadi `disetujui` setelah pengguna menyetujui.
