# RULES.md — Aturan Main

Berlaku untuk setiap hunt dengan paket ini. Bila aturan program lebih ketat,
aturan program menang.

## 1. Scope dulu, berizin saja
- Peta in-scope vs out-of-scope resmi (aset, impacts, exclusion, fee/KYC,
  larangan laporan AI) sebelum menggali. Lead di luar scope ditandai sejak
  awal, tidak digali kecuali rantai ke dampak in-scope terbukti.
- Hanya aset dalam scope, akun/objek canary sendiri, fork/testnet lokal.
  Tidak menyentuh akun/data orang lain, tidak mainnet untuk ekstraksi.

## 2. Urutan tidak dibalik
Scope → permukaan → canary → subset metode maks ±40 skor permukaan → uji
dalam → artefak bukti → cek sebelum lapor → tulis/kirim. Administrasi
checklist tidak mendahului permukaan/canary. Metode terblokir dilewati
beralasan tertulis; hunt tidak berhenti di metode itu.

## 3. Bukti, bukan klaim
- Membaca bukan mencoba. Metode berstatus dicoba wajib artefak:
  perintah/berkas/angka (log tool/fork, diff saldo, respons canary, sha256).
- Kontrol negatif wajib sebelum vonis terbukti dan sebelum angka reward.
- Kelas fund-loss (direct/indirect/none) tidak melebihi yang dibuktikan PoC.
- Vonis nol hanya untuk metode yang benar-benar dicoba; permukaan terblokir
  dinyatakan terblokir, tidak diklaim bersih. 100% permukaan terjangkau
  bukan audit absolut — celah stateful/fork/auth/private-tracker disebut.

## 4. Gerbang sebelum paket
Tracker repo target sudah melaporkan (Gate 8), versi deprecated (Gate 9),
rilis yang sedang dikirim sudah diperbaiki (Gate 10), duplikat diri,
impacts in scope, mekanik reward nyata, format venue. Paket yang menginap
dicek ulang sebelum kirim.

## 5. Fee, KYC, submit — keputusan operator
Fee tidak menghalangi hunt; fee diverifikasi dan dilaporkan lawan reward
realistis. Membayar fee, KYC/identitas, dan submit adalah langkah operator;
agen menyiapkan paket dan tidak submit kecuali perintah kirim eksplisit
per kasus. Program yang melarang laporan AI: agen menyediakan format,
PoC, fakta terverifikasi, dan panduan platform; teks final ditulis operator
sendiri dan submit bagian operator.

## 6. Fokus dalam, bukan lebar
Sedikit target digali dalam berhari-hari. Delta segar pemicu masuk, bukan
alasan audit dangkal. Tidak pindah bounty kecuali operator memerintahkan
hunt di program lain. Lantai cakupan 90%, target 100% permukaan terjangkau.

## 7. Kebersihan kredensial & data
Kredensial hanya di Secure Vault / berkas 0600, tidak pernah dicetak ke log
atau chat. Rahasia dan temuan belum terungkap tidak dikirim ke relay/model
eksternal. Akun uji hanya dalam scope yang mengizinkan; KYC memakai
identitas utama operator.

## 8. Metode dibekukan, hasil yang bicara
Jumlah metode tidak dikejar. Tiap metode yang dipakai dicatat di buku hasil
dengan artefak; KPI = temuan tervalidasi per 10 jam hunt. Metode lemah
bukan jalur utama, tetap boleh dipakai bila permukaan cocok. Kandidat baru
karantina sampai terbukti di hunt sungguhan.

## Penempatan kode

- Kode yang dijalankan tinggal di `scripts/` folder skill pemiliknya;
  `SKILL.md` hanya alur ringkas + routing + perintah menjalankan kode itu.
- Script hanya analisis lokal/artefak/cek (tanpa jaringan ke target);
  keluarannya lead/inventaris, bukan vonis.
- Tiap script wajib punya `self-test` yang jalan dengan data fiktif lokal.
