# K3. Skema Materi Tadabbur

Satu berkas per unit hafalan (sub-tema atau pecahan): `data/tadabbur/NNN/aaa-bbb.json` (contoh: `data/tadabbur/018/001-005.json`). Contoh lengkap: `contoh/tadabbur-055-1-1.json`.

```json
{"surah": 55, "dari": 1, "sampai": 4,
 "inti_tema": "satu kalimat padat",
 "ayat": [{
   "no": 2,
   "per_kata": [[1, "telah mengajarkan"], [1, "Al-Qur'an"]],
   "cue_arab": [1, 2],
   "cue_makna": "Mengajarkan Al-Qur'an",
   "mufradat": [{"kata": [1, 1], "penjelasan": "Kata ini …", "rujukan": ["muyassar"]}],
   "tadabbur": "1–2 kalimat inti",
   "mendalam": [{"judul": "Pesan Utama", "isi": "…"}]
 }],
 "penutup": {"ringkasan": "…", "muhasabah": ["…?"], "amal": ["…"]}
}
```

## Cara mengisi
- Judul tidak ditulis di sini; skrip mengambilnya dari K5 atau berkas pecahan.
- **Nomor kata** mengikuti keluaran `scripts/ayat.py`.
- **per_kata**: `[jumlah kata, arti]`, berurutan, totalnya harus sama dengan jumlah kata ayat. Gabungkan frasa hanya bila artinya tidak bisa dipisah. Huruf muqaththa'ah satu kesatuan.
- **cue_arab** dan **mufradat.kata**: `[mulai dari kata ke-, banyaknya]`.
- **cue_arab**: pembuka ayat yang paling membantu mengingat (1–3 kata). **cue_makna**: 2–5 kata.
- **mufradat**: semua isim, fi'il, dan huruf yang memengaruhi makna. Jelaskan makna bahasa lalu kaitkan dengan tafsir.
- **mufradat** tiap lafaz: 2–3 kalimat (akar kata dan makna asal, makna dalam ayat ini, faedahnya). Akar kata yang tidak didukung teks yang dibaca dilewati.
- **tadabbur**: 2–4 kalimat inti.
- **mendalam** (syarat kedalaman): tiap ayat wajib memuat Pesan Utama dan Amal. Ma'rifatullah, Dimensi Hati, dan Muhasabah dimuat bila relevan dan didukung tafsir. Pesan Utama 3–5 paragraf (tiap paragraf 2–4 kalimat, dipisah \n\n; cukup 1–2 paragraf bila bahan tafsirnya sedikit); poin lain satu paragraf, atau 3–5 butir (tiap butir satu baris diawali "• ", dipisah \n). Cakupan tiap dimensi mengikuti "Pedoman Konten" di P2.
  - Pesan Utama menyebut apa yang dijelaskan tafsir dan nama kitabnya.
  - Muhasabah berupa pertanyaan kepada diri; Amal konkret dan bisa dilakukan hari itu.
  - Tambahkan "Kaitan Ayat" untuk hubungan dengan ayat sebelum atau sesudahnya.
  - Poin wajib yang tidak didukung tafsir dilewati dan disebut di "Perlu dicek". Jangan memanjangkan dengan pengulangan.

Jangan menulis teks Arab ayat atau terjemahan di JSON; skrip yang mengisinya.
