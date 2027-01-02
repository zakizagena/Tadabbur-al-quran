# K1. Standar Akurasi dan Rujukan

## Teks
- Arab: `data/quran/tanzil-uthmani.json`. Terjemahan: `data/quran/kemenag.json`. Keduanya dibaca dengan `python3 scripts/ayat.py <surah> <awal> <akhir>`.
- Basmalah pembuka surah (selain Al-Fatihah) tidak dihitung bagian ayat 1; skrip sudah memisahkannya.

## Tafsir
Ambil dengan `python3 scripts/tafsir.py <surah> <awal> <akhir> <kode…>`.

| Kode | Kitab | Kapan dipakai |
|---|---|---|
| muyassar | Al-Muyassar | wajib, makna pokok |
| saddi | As-Sa'di | wajib, faedah dan tazkiyah |
| katsir | Ibnu Katsir | wajib, atsar dan penjelasan ayat dengan ayat |
| baghawi | Al-Baghawi | selalu diambil, pembanding makna |
| gharib | Gharib al-Qur'an (Ibnu Qutaibah) | selalu diambil, rujukan bahasa utama |
| thabari | Ath-Thabari | bila ada perbedaan makna |
| qurthubi | Al-Qurthubi | ayat hukum |
| syinqithi, syaukani, jalalain | pendukung | bahasa dan penguat |

- Isi kolom `rujukan` hanya dengan kode yang teksnya dibaca.
- Perbedaan pendapat mufassir disebut ringkas, jangan diputuskan sendiri.
- Hadis hanya bila muncul dalam teks tafsir yang dibaca, dengan perawinya sebagaimana tertulis di situ. Riwayat yang dinilai lemah atau tidak jelas tidak dipakai.
- Rujukan berstatus Lampiran di K7 hanya dikutip bila teksnya dilampirkan pengguna. Manhajnya boleh menjadi arah refleksi tanpa mengaku mengutip.

## Daftar rujukan
Daftar lengkap kitab, mushaf, Atsar Salaf, dan terjemahan ada di K7 (`knowledge/K7-sumber-rujukan.md`). Tabel di atas hanya mengatur kapan kitab diambil lewat skrip.

## Tadabbur
- Bertumpu pada makna tafsir. Tidak spekulatif, tidak memaksakan "rahasia angka" atau cocoklogi.
- Muhasabah berupa pertanyaan kepada diri. Amal harus konkret dan bisa dilakukan hari itu.
