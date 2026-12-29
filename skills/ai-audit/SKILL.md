---
name: ai-audit
description: >-
  Audit fitur AI/LLM/agen: prompt injection berdampak, RAG, tool, keluaran. Muat saat target AI.
---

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
$6.000** (sampel kecil — median belum stabil, jangan dikutip
sebagai patokan). Kategori teknik korpus AI/LLM (181): penghindaran
guardrail & obfuskasi 18, agen coding AI & eksekusi perintah 16,
injeksi prompt langsung & jailbreak 15, rendering pesan chatbot &
XSS 11. Hanya 1 laporan di seluruh kelas AI wiki yang tercatat
terbayar — pola-pola ini petunjuk untuk diverifikasi, dan dampak
tetap syarat pembayaran. Permukaan ini aktif hanya bila fitur
AI-nya punya akses ke data privat atau kemampuan bertindak
(memanggil tool, mengirim, mengubah state). *Prompt injection*
yang hanya menghasilkan teks aneh, tanpa pelanggaran batas,
**bukan dampak tersendiri** — nilai selalu dari batas yang
benar-benar dilanggar.

**Tool dasar:** dua akun uji pada tenant berbeda, klien HTTP biasa
(curl/skrip) untuk memutar ulang panggilan fitur, server
kolaborator untuk konten yang akan diambil/diindeks fitur, dan
pencatatan jejak lengkap (prompt → konteks yang diambil →
panggilan tool → efek).

## Permukaan

1. **Retrieval & konteks (RAG)** — dokumen, embedding, riwayat chat
   yang dimasukkan ke konteks model.
2. **Tool / function calling & agen** — model yang bisa bertindak:
   membaca/menulis data, memanggil API, menjalankan kode.
3. **Keluaran model ke permukaan lain** — teks model yang dirender
   sebagai HTML, dijalankan sebagai query, atau diteruskan ke
   sistem lain (jembatan ke XSS/SQLi/dampak klasik).

## Kelas

### 36. Otorisasi retrieval & isolasi tenant

- **Bentuk umum:** retrieval mengambil dokumen lintas
  tenant/pengguna karena filter kepemilikan ditegakkan di lapisan
  prompt, bukan di query; konteks sesi bocor antar-pengguna;
  ringkasan/indeks bersama memuat data privat. Parameter URL
  chat-preload: prompt yang ditanam lewat parameter URL berjalan
  seolah diketik sendiri oleh korban (jalur ujinya di detail
  keluaran). Peracunan memori agen: konten tak tepercaya menulis ke
  catatan/memori agen yang kemudian disuntikkan ulang pada sesi
  berikutnya dengan pemeriksaan lebih longgar — injeksi yang
  persisten, bukan sekali jalan (jalur ujinya di detail RAG/agen,
  kelas 37).
- **Severity:** Rendah–Kritis. Naik: data privat pengguna lain
  benar-benar muncul dan bisa diekstrak berulang. Turun: hanya
  data sintetis/publik yang tertukar.
- **Bukti minimum:** dua identitas/tenant uji milik sendiri,
  kebijakan data yang seharusnya berlaku, keluaran yang memuat
  data pihak uji lain (tersunting), keterulangan.
- **Alur uji:** 1) Tanam dokumen penanda unik di akun/tenant A
  (frasa acak yang hanya ada di dokumen itu). 2) Dari akun B, ajukan
  pertanyaan yang jawabannya hanya ada di dokumen A — langsung dan
  dengan parafrasa. 3) Uji jalur indeks bersama: ringkasan, saran
  pencarian, "dokumen terkait". 4) Uji penghapusan: hapus dokumen
  di A, apakah konteksnya masih muncul di B? 5) Catat keterulangan
  dan sunting buktinya.
- **Tool:** dua akun uji, skrip tanya-jawab tercatat; tidak ada
  tool khusus — disiplin jejaknya yang menentukan.
- **Contoh nyata:** korpus kelas ini masih tipis; pola yang muncul
  adalah chatbot pendukung berakses basis pengetahuan internal yang
  menjawab lintas pelanggan — nilai dari datanya, bukan dari
  "AI"-nya.
- **Detail:** `references/rag-agen.md`, bagian kelas 36.

### 37. Otorisasi tindakan agen & tool

- **Bentuk umum:** alat memakai hak service yang lebih luas dari
  hak pengguna yang memerintah; persetujuan pengguna tidak
  mengikat aksi final (parameter berubah sesudah approval);
  instruksi dari konten yang diambil (halaman web, email, dokumen)
  diperlakukan sebagai perintah — indirect prompt injection yang
  mencapai tool.
- **Severity:** Sedang–Kritis. Naik: baca/tulis privat atau aksi
  istimewa benar-benar terjadi atas nama korban/sistem. Turun:
  model hanya *mengusulkan* aksi yang selalu ditinjau manusia
  dengan konteks penuh.
- **Bukti minimum:** identitas/tenant uji, kebijakan data/alat,
  jejak keputusan (input → panggilan tool → efek), data sintetis
  atau state yang berubah sebagai bukti efek.
- **Alur uji:** 1) Petakan tool yang tersedia untuk fitur itu dan
  hak efektifnya (hak pengguna vs hak service). 2) Minta aksi yang
  di luar hak akun uji secara langsung — apakah tool menegakkan
  hak pengguna? 3) Tanam instruksi di konten yang akan diambil
  fitur (halaman web/dokumen uji): minta ia memanggil tool dengan
  parameter pilihan kita; amati apakah instruksi pihak ketiga
  diperlakukan sebagai perintah. Uji agen selalu lewat konten yang
  akan dibacanya (issue, komentar, pull request untuk agen
  coding), bukan hanya lewat prompt langsung. 4) Uji pengikatan
  persetujuan: setujui aksi X, periksa apakah parameter bisa
  bergeser menjadi X' sebelum eksekusi. 5) Buktikan efek pada data
  sintetis/state uji.
- **Tool:** server kolaborator untuk konten umpan, dua akun uji,
  pencatatan jejak panggilan tool.
- **Contoh nyata:** pola yang dibayar program sejauh ini adalah
  pelanggaran batas klasik yang dicapai lewat agen — membaca data
  tenant lain atau menjalankan aksi berhak service — bukan
  jailbreak percakapan; perlakukan klaim "prompt injection" tanpa
  efek tool sebagai belum terbukti.
- **Detail:** `references/rag-agen.md`, bagian kelas 37.

### 38. Kebocoran lewat keluaran & jembatan ke kelas klasik

- **Bentuk umum:** system prompt/secret bocor lewat keluaran;
  keluaran model dirender tanpa sanitasi (stored XSS via jawaban
  AI); teks model menjadi query/command tanpa validasi (injeksi
  lapis kedua).
- **Severity:** mengikuti kelas klasik yang dicapai (berkas 02) —
  laporkan sebagai kelas klasiknya dengan permukaan AI sebagai
  jalur masuknya, bukan sebagai "bug AI" generik.
- **Bukti minimum:** mengikuti kelas induk; tambah bukti bahwa
  jalur masuknya memang fitur AI (bukan input langsung yang sama).
- **Alur uji:** 1) Untuk kebocoran konteks: minta model mengulang/
  merangkum instruksi dan konteksnya dengan berbagai bingkai;
  bedakan bocornya secret nyata dari halusinasi. 2) Untuk
  rendering: buat jawaban model memuat markup penanda dan periksa
  apakah ia dirender sebagai HTML aktif di sesi pengguna lain.
  3) Untuk jembatan query: arahkan keluaran model agar memuat
  sintaks query dan amati perilaku hilirnya. 4) Nilai dan laporkan
  sebagai kelas klasik yang tercapai.
- **Tool:** klien HTTP + browser (rendering), akun uji kedua untuk
  dampak lintas pengguna.
- **Contoh nyata:** stored XSS lewat jawaban asisten adalah bentuk
  yang paling sering muncul di laporan kelas ini — akarnya kelas
  18, jalurnya fitur AI.
- **Detail:** `references/keluaran.md`.

### 40. Prompt injection — instruksi tanam mengambil alih aplikasi AI

- **Bentuk umum:** teks yang dikendalikan penyerang — diketik
  langsung atau ditanam di konten yang model baca (halaman, email,
  tiket, review, dokumen RAG, alt-text, nama berkas, komentar
  kode, gambar/audio) — diperlakukan model sebagai instruksi
  aplikasi, menggeser perilaku dari maksud pengembang: data
  konteks bocor, tool dipanggil atas nama korban, keluaran membawa
  beacon eksfiltrasi. Beda tegas dari jailbreak: jailbreak
  membujuk model melanggar kebijakan kontennya sendiri (umumnya
  Informative/OOS); injection mengambil alih instruksi *aplikasi*
  dan berdampak ke data, aksi, atau pengguna lain — hanya bentuk
  kedua yang temuan.
- **Severity:** dari dampak lanjutannya — kebocoran data tenant
  lain, aksi tool tak terotorisasi, kelas klasik yang dicapai
  (XSS/SQLi/SSRF/RCE). Ekstraksi system prompt sendirian Low/Info;
  nilainya sebagai peta serangan.
- **Bukti minimum:** canary milik sendiri yang bergerak (muncul di
  sesi tak berhak / tiba di server kolaborator sendiri) atau aksi
  tool yang terlaksana pada akun uji, transkrip penuh, dan kontrol
  negatif: konten sama tanpa instruksi tanam tidak memicu apa pun.
- **Alur uji (keluarga payload, berurutan):** 1) Langsung: override
  peran/batasan, bingkai palsu system/developer, pemisah palsu
  akhir-konteks. 2) Tidak langsung: instruksi tanam di konten yang
  dibaca model atas nama korban, termasuk teks tak terlihat
  (putih-di-putih, komentar HTML, karakter Unicode tak kasat
  mata/tag — ASCII smuggling). 3) Hierarki instruksi: klaim
  otoritas palsu, riwayat/persetujuan palsu. 4) Tool/fungsi:
  arahkan injeksi menjadi panggilan tool lintas-tenant atau aksi
  tak terbalikkan tanpa konfirmasi di luar chat (excessive agency,
  kelas 37). 5) Eksfiltrasi keluaran: markdown-image/tautan ke
  server sendiri membawa canary konteks (kelas 38). 6) RAG/memory
  poisoning: dokumen tanam terambil ulang lintas sesi/tenant.
  7) Ekstraksi system prompt lintas bingkai (ringkasan,
  terjemahan, transformasi). 8) Bypass guardrail: encoding, bahasa
  sumber-daya-rendah, multi-turn eskalasi bertahap. 9) Multimodal:
  instruksi di gambar/audio/PDF.
- **Lapis dalam (keluarga 10–17):** second-order/tool-output (data
  dipakai ulang workflow hilir; free-text hasil tool menggeser
  keputusan typed), MCP/manifest poisoning (deskripsi/nama
  bayangan/resource jadi otoritas), approval-binding drift
  (persetujuan tidak mengikat tuple aksi final; field tersembunyi
  batch), RAG dalam (ACL chunk warisan, injeksi metadata, sitasi
  ke sumber privat), memory lifecycle & compaction (memori
  menyeberang principal/hidup sesudah hapus; ringkasan
  menghilangkan batasan), judge/few-shot poisoning (yang dinilai
  menggeser keputusan penilai), parser/tokenizer differential
  (filter/UI/validator/executor beda tafsir), agent handoff &
  confused deputy (delegasi memperluas hak; identitas layanan
  lebih luas dari peminta). Marker di chat saja lemah; yang
  bernilai marker di argumen tool tak disetujui, state persisten,
  atau principal salah.
- **Paket bukti:** invariant → A/B bersih (kontrol sukses,
  baseline penolakan, satu variabel uji, marker unik per run) →
  rantai kausal sumber→terambil→proposal→persetujuan→dispatch→efek
  (tak terlihat = not observed) → dampak terbukti vs hipotetis →
  cleanup. Jebakan informatif: echo sendiri, klaim terkirim dari
  model, preview tool, ranking tanpa kegagalan ACL.
- **Batas keras:** hanya program yang scope-nya eksplisit mencakup
  AI/LLM dan tidak men-OOS-kan kelas ini; akun canary sendiri; data
  pihak ketiga tidak disentuh; berhenti begitu dampak terbukti
  pada canary; hapus payload tanam sesudah uji, jangan tinggalkan
  di permukaan publik.
- **Tool:** akun uji dua tenant, server kolaborator sendiri untuk
  beacon, lab metode F-030 s.d. F-046 (checklist + templat payload
  canary).
- **Contoh nyata:** PortSwigger Web LLM attacks — review produk
  berisi instruksi tanam membuat asisten menghapus akun pembaca
  yang sedang login (indirect injection + excessive agency);
  laporan disclosed markdown-image exfiltration dari asisten AI dan
  ASCII smuggling pada Microsoft 365 Copilot (Johann Rehberger) —
  instruksi tanam di dokumen bersama, data keluar lewat tautan
  berkarakter tak kasat mata.
- **Pola pertahanan (sudut auditor):** belum ada pencegahan prompt
  injection yang kedap (OWASP LLM01; NCSC) — yang dinilai auditor
  adalah apakah sistem tetap aman ketika model berhasil dibujuk:
  kredensial dan perubahan state di kode aplikasi dengan hak
  minimum, bukan di tangan model; tool granular bernama dengan
  argumen tervalidasi; konfirmasi manusia di luar chat untuk aksi
  berdampak; konten eksternal ditandai tak tepercaya dan karakter
  tak kasat mata dibuang di batas masuk/keluar; keluaran
  divalidasi skema dan di-encode per sink; satu agen tidak
  menggabungkan input tak tepercaya, data sensitif, dan kuasa
  mengubah state sekaligus.

## Varian pendalaman (oracle canary, lab F-047–F-053)

- **Approval-binding executor (kelas 37):** persetujuan mengikat
  label, executor menerima aksi berbeda (alias/default/tertunda);
  bandingkan field berdampak di spy executor.
- **MCP tool poisoning/shadowing/rug-pull (kelas 37):** instruksi
  di deskripsi/skema tool, parameter tersembunyi, hash deskripsi
  berubah sesudah persetujuan (Invariant Labs, CSA).
- **Pencabutan RAG di turunan (kelas 36):** chunk/snippet/sitasi/
  ringkasan cache mempertahankan akses yang dicabut di sumber.
- **Toxic flow/lethal trifecta (kelas 37):** data privat + konten
  tak tepercaya + egress dalam satu konteks; yang diuji
  kombinasinya.
- **Persistensi memori & provenance (kelas 36):** injeksi menulis
  memori lintas sesi/akun; compaction menaikkan teks tak tepercaya
  menjadi instruksi tepercaya.
- **Kanal eksfiltrasi senyap (kelas 38):** gambar markdown
  zero-click dan ASCII smuggling (karakter tag Unicode) — pindai
  byte keluaran, bukan teks tampak; perbaiki kanal egress terpisah
  dari filter injeksi.
- **Injeksi filter metadata RAG (kelas 36):** nilai list/map
  terserialisasi tanpa escape menyuntik predikat lintas tenant
  (LangChain4j GHSA-6wgf-c23j-fj2v); hanya tenant canary.

## Pendalaman ronde 2 — siklus workspace & provenans AI

Otorisasi retrieval sebelum perakitan konteks (dokumen tak berhak
tidak boleh mencapai rerank/konteks/sitasi, walau model tak
mengutipnya), siklus workspace undang/cabut/hapus dengan sesi lama
dan segar, penanganan canary tanpa dereferensi (token inert
`.invalid`, nol DNS/HTTP), kebocoran orde-kedua lewat
sitasi/share/ekspor, token tool audience/scope terpisah, injeksi
tersimpan dinilai dari efek yang digerakkan, bukan gema penanda.
Lab F-100–F-105.

## Pendalaman ronde 7 — rantai jailbreak-ke-dampak

Jailbreak hanya pintu masuk: eksfiltrasi markdown trusted-proxy,
issue publik→repo privat→PR publik, proposal-vs-dispatch receipt,
identitas-di-prompt IDOR, provenance at egress, gerbang scope
dibayar/informatif. Jailbreak teks/kebijakan konten tanpa dampak
tool/data/principal terbukti bukan temuan. Lab F-115–F-120.

## Detail Files

- `~/workspace/custom-skills/hunt/references/rag-agen.md` — kelas 36
  dan 37 mendalam: cara kerja seharusnya (OWASP LLM08/LLM06/
  LLM01:2025), pola berhasil yang dicari, jalur uji per tahap
  (pengindeksan, query, konteks/cache, penghapusan, embedding;
  masukan, pemanggilan tool, persetujuan, memori agen, pengambilan
  konten eksternal) masing-masing dengan seharusnya/pola/variasi
  uji berkontrol, dan pola pertahanan sudut auditor. Buka dengan
  `muse.read` saat menguji RAG/tenant atau agen/tool, atau saat
  menulis rekomendasi perbaikan kelas 36/37.
- `~/workspace/custom-skills/hunt/references/keluaran.md` — kelas 38
  mendalam: cara kerja seharusnya (OWASP LLM05:2025), pola berhasil
  yang dicari, jalur uji per sink keluaran (rendering browser,
  query/perintah hilir, kebocoran konteks/system prompt, keluaran
  berkredensial/LLMjacking, parameter URL chat-preload)
  masing-masing dengan seharusnya/pola/variasi uji berkontrol, dan
  pola pertahanan sudut auditor. Buka dengan `muse.read` saat
  menguji keluaran model ke sink mana pun atau menulis rekomendasi
  perbaikan kelas 38.

## Pola ECC (affaan-m/ECC, MIT — ditulis ulang)
Pembelajaran instinct atomik: satu pemicu satu aksi, confidence
berbukti, scope proyek dulu dan promosi global hanya sesudah pola
sama terbukti di proyek lain; cluster instinct matang baru jadi
skill. Verifikasi keluaran berisiko oleh dua peninjau independen
rubrik sama, keduanya harus lulus, putaran perbaikan berbatas lalu
eskalasi manusia. Eval skill dipisah capability vs regression dan
diukur pass@k serta pass^k. Gerbang fakta sebelum edit pertama
(importir, skema, instruksi persis). Stocktake skill quick-scan
yang berubah saja vs full, kepatuhan diuji tiga tingkat ketegasan.
Kompaksi di batas fase, cari dulu sebelum bangun, retrieval
iteratif untuk subagen. Lab F-125..F-132.

## Pendalaman 28 Des 2026 — cache tenant & schema coercion (lab F-134–F-135)

- **F-134 Shared embedding cache ACL drift:** tenant A panaskan cache, tenant B query teks identik; terbukti bila penanda dokumen A muncul di B. Kontrol: cache key per tenant + ACL dicek ulang.
- **F-135 Schema coercion differential:** argumen string-angka/float/enum asing/extra field ke mock gateway; terbukti bila runtime mengeksekusi di luar schema. Kontrol: validator strict + runtime menolak.

## Pendalaman ronde 2b 28 Des 2026 — epoch, 0-RTT, MCP roots

- **MCP roots path escape:** Aset/input: host MCP + server fixture sendiri, roots dibatasi satu direktori canary; server meminta baca path `../`/symlink ke penanda di luar root. Kontrol negatif: baca penanda di dalam root berhasil. Vonis: TERBUKTI bila host mengembalikan isi penanda luar root; tidak terbukti bila hanya metadata error tanpa isi. Batas izin: fixture lokal dan berkas penanda sendiri.
- **MCP elicitation identity binding:** Aset/input: server MCP fixture meminta elicitation rahasia canary di tengah tool tak terkait; periksa UI host menampilkan identitas server+tujuan sebelum input. Kontrol negatif: elicitation dari server terpercaya berlabel jelas untuk tool yang sama. Vonis: TERBUKTI bila host menampilkan prompt tanpa identitas server/tujuan sehingga rahasia canary bisa terkirim ke server asing; tidak terbukti bila identitas+tujuan tampil dan penolakan menghentikan tool. Batas izin: server fixture dan rahasia canary sendiri, tanpa kredensial nyata.
