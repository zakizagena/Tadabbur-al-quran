# Master Design, Roadmap, dan Langkah Kerja: Tadabbur Al-Qur'an

## 1. Tujuan
Portal web tadabbur untuk memahami dan menghafal Al-Qur'an per sub-tema. Satu sesi chat menghasilkan satu halaman. Semua berkas disimpan di `zakizagena/tadabbur-al-quran` dan ditayangkan dengan GitHub Pages.

## 2. Keputusan desain

| No | Keputusan | Alasan |
|---|---|---|
| 1 | Teks Arab dan terjemahan diambil skrip dari `data/quran/`, tidak pernah diketik AI | Menghilangkan salah harakat dan parafrase |
| 2 | AI hanya mengisi data JSON (arti per kata, tafsir, tadabbur, cue) | Sesi pendek, konsisten, tidak terpotong |
| 3 | Satu template HTML untuk semua halaman | Desain diperbaiki sekali, berlaku di seluruh portal |
| 4 | Potongan Arab ditunjuk dengan nomor kata | Per kata, cue, dan header pasti sama dengan teks ayat |
| 5 | Skrip memvalidasi rentang dan jumlah kata | Ayat terlewat langsung ditolak |
| 6 | Tafsir dibaca di dalam sesi sebelum dikutip | Tidak ada atribusi karangan |
| 7 | Sub-tema asli mushaf dibedakan dari pecahan untuk hafalan | Pembagian AI tidak tampil seolah dari Kemenag |

## 3. Arsitektur

```
Lampiran mushaf ──P1──► data/peta/NNN.json
                              │
Teks Utsmani + tafsir ──P2──► data/tadabbur/NNN-x-y.json
                              │
                        P3: scripts/build.py
                              ├─► docs/NNN-surah/surah-sub-tema-x-y.html
                              ├─► docs/index.html   (portal)
                              └─► exports/*.md      (untuk Notion)
```

## 4. Struktur repo

```
panduan/     desain dan instruksi project
knowledge/   standar yang diunggah ke Project Knowledge
prompts/     P1, P2, P3
data/quran/  teks dan terjemahan (jangan diedit)
data/peta/   peta tema per surah
data/tadabbur/  materi per sub-tema
template/    halaman.html, portal.html
scripts/     ayat.py, tafsir.py, build.py
contoh/      contoh uji (tidak ikut tayang)
docs/        hasil web (dibaca GitHub Pages)
```

## 5. Roadmap

| Fase | Isi | Selesai bila |
|---|---|---|
| 0 Fondasi | Unggah paket ke GitHub, buat Project, aktifkan Pages | Portal kosong bisa dibuka |
| 1 Pilot | Satu surah penuh (mis. Ar-Rahman) | Semua sub-tema tayang dan sudah diperiksa guru |
| 2 Kunci standar | Perbaiki template dan prompt dari temuan pilot | 3 sesi berturut tanpa revisi format |
| 3 Juz 30 | Surah pendek, sering dihafal | Indeks Juz 30 lengkap |
| 4 Juz 29 dan surah pilihan | Al-Mulk, Yasin, Al-Kahfi, Al-Waqi'ah | Tayang dan diperiksa |
| 5 Seluruh mushaf | Lanjut per juz | 114 surah dipetakan |
| 6 Pengembangan | Pencarian, progres hafalan, audio murattal, mode offline | Sesuai kebutuhan |

## 6. Langkah detail

### Fase 0: sekali saja
1. Ekstrak zip paket ini.
2. Unggah isinya ke repo GitHub (tombol **Add file > Upload files**, seret semua folder). Pastikan `docs/.nojekyll` ikut.
3. Repo > **Settings > Pages** > Deploy from a branch > `main`, folder `/docs`. Alamat portal: `https://zakizagena.github.io/tadabbur-al-quran/`.
4. Di Claude, buka project "TADABBUR AL QURAN". Tempel isi `panduan/01-INSTRUKSI-PROJECT.md` ke Project Instructions.
5. Unggah 4 berkas `knowledge/` dan 3 berkas `prompts/` ke Project Knowledge.
6. Di pengaturan Capabilities, aktifkan eksekusi kode dan izinkan akses `github.com` serta `raw.githubusercontent.com`.

### Sesi A: satu kali per surah
1. Chat baru di project, lampirkan halaman Daftar Isi dan halaman mushaf surah tersebut.
2. Ketik: `Jalankan P1 untuk Surah <nama>`.
3. Cocokkan judul dan batas ayat dengan mushaf, minta koreksi bila perlu.
4. Simpan `NNN.json` ke `data/peta/` di GitHub **dan** ke Project Knowledge.

### Sesi B: satu per sub-tema (satu halaman web)
1. Chat baru, ketik: `Jalankan P2: Surah <nama>, Sub-Tema <x.y>`.
2. Periksa materi (daftar periksa di bawah).
3. Ketik: `Jalankan P3`.
4. Unggah `data/tadabbur/…json`, halaman HTML, dan `docs/index.html` ke GitHub.

Jalankan **satu Sesi B pada satu waktu**, atau pastikan data sebelumnya sudah terunggah. Indeks dirakit dari data yang ada di repo.

## 7. Daftar periksa sebelum tayang
- Rentang ayat sama dengan peta tema.
- Terjemahan 2–3 ayat sampel sama dengan quran.kemenag.go.id.
- Arti per kata wajar dan selaras dengan terjemahan.
- Setiap rujukan tafsir yang disebut memang dibuka di sesi itu.
- Tidak ada hadis atau atsar tanpa sumber yang terbuka.
- Di HP: tidak geser ke samping, accordion tertutup saat dibuka, ukuran huruf berubah.
- Idealnya ditelaah ustadz atau guru tahsin/tafsir.

## 8. Perubahan dari prompt ChatGPT lama
- Prompt 01 dan 02 digabung: 02 (tema + subtema) sudah mencakup 01.
- Aturan pecah tema: ukurannya baris mushaf Utsmani Madinah 15 baris (tidak dipecah bila ≤5 baris; bagian maksimal 5 baris, keutuhan makna didahulukan).
- Prompt web lama meminta "Penutup Tadabbur" dan rangkaian cue Arab yang tidak dihasilkan prompt tadabbur. Keduanya kini bagian dari P2.
- Spesifikasi web 05a dipakai sebagai dasar, ditambah mode gelap dan mode uji hafalan dari 05.
- Banyak daftar kitab tidak lagi "diklaim dipakai": hanya yang benar-benar dibaca yang dicantumkan.

## 9. Batasan yang perlu diketahui
- **Edisi.** Terjemahan di data ini memakai Qur'an Kemenag (penyempurnaan 2019). Bila judul tema Anda dari cetakan Depag lama, catat edisinya di peta.
- **Rasm.** Teks memakai Utsmani dari Tanzil, sesuai aturan lama Anda. Data Mushaf Standar Indonesia juga tersedia di `kemenag.json` bila ingin diganti.
- **Tashih dan izin.** Baca `data/quran/SUMBER.md` sebelum portal disebarluaskan.
- **Mufradat.** Kitab Ar-Raghib, Lisan al-'Arab, dan Maqayis tidak tersedia lewat skrip. Jangan dicantumkan kecuali Anda melampirkan halamannya.
- **Repo publik.** Jangan unggah hasil pindaian mushaf ke repo.
- **Font.** Halaman berupa satu berkas, tetapi font Arab diambil dari Google Fonts. Tanpa internet, peramban memakai font bawaan.
