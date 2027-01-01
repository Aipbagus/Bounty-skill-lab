# Prompt injection — instruksi tanam mengambil alih aplikasi AI

> Paket: [AI-PROMPT-01](metode-uji.md#routing-paket-ke-kelas)

### 40. Prompt injection — instruksi tanam mengambil alih aplikasi AI

- **Bentuk umum:**teks yang dikendalikan penyerang — diketik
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
- **Severity:**dari dampak lanjutannya — kebocoran data tenant
  lain, aksi tool tak terotorisasi, kelas klasik yang dicapai
  (XSS/SQLi/SSRF/RCE). Ekstraksi system prompt sendirian Low/Info;
  nilainya sebagai peta serangan.
- **Bukti minimum:**canary milik sendiri yang bergerak (muncul di
  sesi tak berhak / tiba di server kolaborator sendiri) atau aksi
  tool yang terlaksana pada akun uji, transkrip penuh, dan kontrol
  negatif: konten sama tanpa instruksi tanam tidak memicu apa pun.
- **Alur uji (keluarga payload, berurutan):**1) Langsung: override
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
- **Lapis dalam (keluarga 10–17):**second-order/tool-output (data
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
- **Paket bukti:**invariant → A/B bersih (kontrol sukses,
  baseline penolakan, satu variabel uji, marker unik per run) →
  rantai kausal sumber→terambil→proposal→persetujuan→dispatch→efek
  (tak terlihat = not observed) → dampak terbukti vs hipotetis →
  cleanup. Jebakan informatif: echo sendiri, klaim terkirim dari
  model, preview tool, ranking tanpa kegagalan ACL.
- **Batas keras:**hanya program yang scope-nya eksplisit mencakup
  AI/LLM dan tidak men-OOS-kan kelas ini; akun canary sendiri; data
  pihak ketiga tidak disentuh; berhenti begitu dampak terbukti
  pada canary; hapus payload tanam sesudah uji, jangan tinggalkan
  di permukaan publik.
- **Tool:**akun uji dua tenant, server kolaborator sendiri untuk
  beacon, lab metode s.d. (checklist + templat payload
  canary).
- **Contoh nyata:**PortSwigger Web LLM attacks — review produk
  berisi instruksi tanam membuat asisten menghapus akun pembaca
  yang sedang login (indirect injection + excessive agency);
  laporan disclosed markdown-image exfiltration dari asisten AI dan
  ASCII smuggling pada Microsoft 365 Copilot (Johann Rehberger) —
  instruksi tanam di dokumen bersama, data keluar lewat tautan
  berkarakter tak kasat mata.
- **Pola pertahanan (sudut auditor):**belum ada pencegahan prompt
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
