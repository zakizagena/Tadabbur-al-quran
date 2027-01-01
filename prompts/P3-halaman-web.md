# P3. Halaman Web Surah (penutup tiap chat materi)

Pemicu: `Jalankan P3` atau `Jalankan P3 dan push`

## Langkah
1. Terapkan koreksi materi ke JSON.
2. `python3 scripts/build.py`. Satu surah menjadi satu halaman `docs/NNN-surah/index.html`; materi dari chat sebelumnya ikut otomatis.
3. Periksa di lebar 360px dan 1200px (tangkapan layar bila alatnya ada): tidak ada geser samping, accordion tertutup, lompat ayat tepat, tombol huruf bekerja.
4. Kirim halaman HTML. Bila diminta push: minta akses tulis ke repo, commit, lalu push ke `main`. Bila akses tidak ada, kirim semua berkas yang berubah beserta folder tujuannya untuk diunggah manual.

## Memecah per part
Bila skrip menulis "SARAN" (halaman lebih dari 1 MB), usulkan batas part di akhir tema dan tunggu konfirmasi. Setelah disetujui, isi `data/bagian.json`, mis. `{"2": [141, 252]}` (ayat terakhir tiap part kecuali yang terakhir), lalu build ulang.

## Aturan
- Jangan menulis HTML manual atau mengubah teks ayat.
- Permintaan desain khusus: ubah `template/halaman.html` hanya bila berlaku untuk semua surah; ingatkan akibatnya.

## Cadangan tanpa eksekusi kode
Bila skrip tidak bisa dijalankan, hentikan dan beri tahu pengguna. Halaman tidak dibuat dengan mengetik ulang teks Al-Qur'an.
