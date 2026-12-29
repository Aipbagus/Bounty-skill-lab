# Arena AI / LLM

Katalog dan metode fitur AI; injection hanya bila scope program
eksplisit mengizinkan pengujian AI/LLM dan tidak men-OOS-kan
kelasnya. Program yang membayar kelas ini masih sedikit dan
definisinya bergerak cepat — selalu baca daftar scope/kelayakan
program; banyak yang men-OOS-kan "jailbreak" dan keluaran ofensif
tanpa pelanggaran data/aksi. Untuk profil kami permukaan ini
paling relevan sebagai *jalur masuk* ke kelas klasik pada target
Web2 yang memasang fitur AI (chatbot berakses data akun, asisten
ber-tool), bukan kategori hunt tersendiri untuk sekarang.

Kelas termuda di korpus: **wiki mencatat 213 laporan, median
$6.000**(sampel kecil — median belum stabil, jangan dikutip
sebagai patokan). Kategori teknik korpus AI/LLM (181): penghindaran
guardrail & obfuskasi 18, agen coding AI & eksekusi perintah 16,
injeksi prompt langsung & jailbreak 15, rendering pesan chatbot &
XSS 11. Hanya 1 laporan di seluruh kelas AI wiki yang tercatat
terbayar — pola-pola ini petunjuk untuk diverifikasi, dan dampak
tetap syarat pembayaran. Permukaan ini aktif hanya bila fitur
AI-nya punya akses ke data privat atau kemampuan bertindak
(memanggil tool, mengirim, mengubah state). *Prompt injection*
yang hanya menghasilkan teks aneh, tanpa pelanggaran batas,
**bukan dampak tersendiri**— nilai selalu dari batas yang
benar-benar dilanggar.

**Tool dasar:**dua akun uji pada tenant berbeda, klien HTTP biasa
(curl/skrip) untuk memutar ulang panggilan fitur, server
kolaborator untuk konten yang akan diambil/diindeks fitur, dan
pencatatan jejak lengkap (prompt → konteks yang diambil →
panggilan tool → efek).


## Permukaan

1. **Retrieval & konteks (RAG)**— dokumen, embedding, riwayat chat
   yang dimasukkan ke konteks model.
2. **Tool / function calling & agen**— model yang bisa bertindak:
   membaca/menulis data, memanggil API, menjalankan kode.
3. **Keluaran model ke permukaan lain**— teks model yang dirender
   sebagai HTML, dijalankan sebagai query, atau diteruskan ke
   sistem lain (jembatan ke XSS/SQLi/dampak klasik).
