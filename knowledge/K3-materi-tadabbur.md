# K3. Skema Materi Tadabbur

Berkas: `data/tadabbur/NNN-x-y.json` (contoh: `055-1-1.json`). Contoh lengkap: `contoh/tadabbur-055-1-1.json`.

```json
{"surah": 55, "sub": "1.1", "dari": 1, "sampai": 4,
 "judul": "salin dari peta",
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
- **Nomor kata** mengikuti keluaran `scripts/ayat.py`.
- **per_kata**: `[jumlah kata, arti]`, berurutan, totalnya harus sama dengan jumlah kata ayat. Gabungkan frasa hanya bila artinya tidak bisa dipisah. Huruf muqaththa'ah satu kesatuan.
- **cue_arab** dan **mufradat.kata**: `[mulai dari kata ke-, banyaknya]`.
- **cue_arab**: pembuka ayat yang paling membantu mengingat (1–3 kata). **cue_makna**: 2–5 kata.
- **mufradat**: hanya lafaz kunci. Jelaskan makna bahasa lalu kaitkan dengan tafsir.
- **mendalam**: pilih yang relevan dari Pesan Utama, Ma'rifatullah, Dimensi Hati, Muhasabah, Amal. Sambungan dengan ayat sebelumnya disebut bila membantu hafalan.

Jangan menulis teks Arab ayat atau terjemahan di JSON; skrip yang mengisinya.
