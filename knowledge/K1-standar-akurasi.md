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
- Karya Ibnul Qayyim, Ibnu Taimiyyah, Ibnu Rajab, dan kamus mufradat klasik hanya dikutip bila teksnya dilampirkan pengguna. Manhajnya boleh menjadi arah refleksi tanpa mengaku mengutip.

## Mushaf acuan
Mushaf Al-Madinah, Hafs 'an 'Asim, terbitan Majma' Raja Fahd (qurancomplex.gov.sa): acuan halaman, 15 baris, dan tanda waqaf. Judul tema tetap dari Daftar Isi terjemahan Depag. Teks ayat tetap dari data/quran/.
Gambar halaman: repo github.com/zakizagena/tadabbur-mushaf, `mushaf/001.webp`–`604.webp` (nomor berkas = nomor halaman). Keterangan tanda waqaf: `lampiran/belakang-23.webp`.

## Rujukan bila dilampirkan pengguna
- Al-Wajiz.
- Mufradat (Ar-Raghib), Lisan al-'Arab (Ibnu Manzhur), Maqayis al-Lughah (Ibnu Faris).
- Miftah Dar as-Sa'adah, Madarij as-Salikin, dan karya lain Ibnul Qayyim; karya Ibnu Taimiyyah dan Ibnu Rajab.

## Atsar Salaf
Tentang makna ayat dan cara berinteraksi dengan Al-Qur'an: hanya yang ada dalam teks tafsir yang dibaca.

## Terjemahan
Hanya Kemenag dari data/quran/kemenag.json.

## Tadabbur
- Bertumpu pada makna tafsir. Tidak spekulatif, tidak memaksakan "rahasia angka" atau cocoklogi.
- Muhasabah berupa pertanyaan kepada diri. Amal harus konkret dan bisa dilakukan hari itu.
