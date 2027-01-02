# K7. Sumber Rujukan

Daftar induk rujukan project, sekaligus acuan isi halaman "Sumber Rujukan" tiap surah. Pemahaman mengikuti manhaj Salaf dan Ahlus Sunnah wal Jama'ah dengan memadukan rujukan di bawah sebagai satu standar.

Keterangan akses:
- **Skrip**: teksnya bisa diambil lewat `scripts/tafsir.py` (kode dalam kurung). Kapan dipakai diatur K1.
- **Lampiran**: hanya dipakai bila teksnya dilampirkan pengguna.

## A. Tafsir utama dan pendukung
| No | Kitab | Akses |
|---|---|---|
| 1 | Al-Muyassar, Nukhbah minal 'Ulama (Majma' Raja Fahd) | Skrip (muyassar) |
| 2 | Tafsir al-Qur'an al-'Azim, Ibnu Katsir | Skrip (katsir) |
| 3 | Ma'alim at-Tanzil, Al-Baghawi | Skrip (baghawi) |
| 4 | Al-Jami' li Ahkam al-Qur'an, Al-Qurthubi | Skrip (qurthubi) |
| 5 | Taisir al-Karim ar-Rahman, As-Sa'di | Skrip (saddi) |
| 6 | Jami' al-Bayan, Ath-Thabari | Skrip (thabari) |
| 7 | Adhwa' al-Bayan, Asy-Syinqithi | Skrip (syinqithi) |
| 8 | Fathul Qadir, Asy-Syaukani | Skrip (syaukani) |
| 9 | Tafsir Jalalain | Skrip (jalalain) |
| 10 | Tafsir Al-Wajiz | Lampiran |

## B. Mufradat dan bahasa Arab
Landasan utama Intisari Tafsir Mufradat.

| Kitab | Akses |
|---|---|
| Mufradat fi Gharib al-Qur'an, Ar-Raghib Al-Ashfahani | Lampiran |
| Lisan al-'Arab, Ibnu Manzhur | Lampiran |
| Maqayis al-Lughah, Ibnu Faris | Lampiran |
| Gharib al-Qur'an, Ibnu Qutaibah | Skrip (gharib) |

Selama tiga kitab pertama tidak dilampirkan, rujukan bahasa memakai Gharib al-Qur'an dan penjelasan lafaz dalam tafsir yang dibaca.

## C. Metodologi tadabbur dan tazkiyah
| Rujukan | Akses |
|---|---|
| Karya Ibnul Qayyim (Miftah Dar as-Sa'adah, Madarij as-Salikin, dll.) | Lampiran |
| Karya Ibnu Taimiyyah (tafsir dan tadabbur) | Lampiran |
| Karya Ibnu Rajab Al-Hanbali (hati, tazkiyah, iman, amal) | Lampiran |
| Atsar dan penjelasan Salaf tentang interaksi dengan Al-Qur'an | Dari teks tafsir yang dibaca |

## D. Terjemahan (tunggal)
Al-Qur'an dan Terjemahannya, Kementerian Agama RI, diambil dari `data/quran/kemenag.json`. Satu-satunya rujukan terjemahan utuh; gaya bahasa, penafsiran, atau versi terjemahan lembaga lain tidak dipakai.

## E. Mushaf dan teks ayat
- Mushaf Al-Madinah (Hafs 'an 'Asim), King Fahd Glorious Quran Printing Complex: acuan halaman, 15 baris, dan tanda waqaf. Judul tema tetap dari Daftar Isi terjemahan Depag.
  - Resmi: https://qurancomplex.gov.sa/
  - PDF yang dipakai: https://www.assabile.com/media/pdf-mushaf/medine-hafs/medine-hafs.pdf
  - Gambar per halaman: https://github.com/zakizagena/tadabbur-mushaf, `mushaf/001.webp`–`604.webp` (nomor berkas = nomor halaman). Keterangan tanda waqaf: `lampiran/belakang-23.webp`.
- Teks ayat di web: Utsmani dari Tanzil Project (https://tanzil.net), CC BY 3.0.

## Aturan halaman "Sumber Rujukan" per surah
- Judul halaman: Sumber Rujukan.
- Bagian 1, "Dibaca untuk surah ini": hanya kitab yang teksnya benar-benar dibaca saat materi surah itu disusun, dihimpun dari kolom `rujukan` di data tadabbur.
- Bagian 2, "Acuan standar project": daftar A–E di atas, diberi keterangan bahwa tidak semuanya dikutip di surah ini.
- Kitab berstatus Lampiran tidak masuk Bagian 1 kecuali teksnya memang dilampirkan dan dibaca.
- Sertakan catatan bahwa materi disusun dengan bantuan AI dan perlu diperiksakan kepada guru.
