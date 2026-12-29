# Kontes dan Platform

## Playbook kontes (Cantina/Sherlock/Code4rena/CodeHawks + kompetisi Immunefi)

- **Ekonomi duplikat (resmi)**: Cantina Points = Full/(1+0,8×(n−1)) —
  High solo 10 poin vs 4,5 per orang pada 2 penemu vs 2,7 pada 3; solo
  High ≈ 3,7× triple-dup. C4 memakai shares 10/3/1 dengan decay 0,9
  dibagi pro-rata. Sherlock: High = 5× Medium dalam Issue Points.
  Konsekuensi taktis: **nilai ada di root cause yang tidak ditemukan
  orang banyak**, bukan di kecepatan menemukan yang jelas.
- **Juri mengelompokkan per ROOT CAUSE**— satu kesalahan logika yang
  sama di 5 kontrak = 1 temuan berisi 5 instans (juri Sherlock menggabung
  bahkan lintas kategori konseptual, mis. "slippage"). Membelahnya jadi
  banyak laporan tidak menambah poin dan merusak reputasi.
- **README kontes adalah satu-satunya sumber kebenaran**(Cantina);
  komentar kode yang bertentangan kalah. Known-issues list dibaca
  sebelum baris kode pertama.
- **Disiplin irisan**: tetapkan irisan + hipotesis tertulis per irisan;
  tutup tiap irisan dengan putusan (kandidat / bersih / lead lemah +
  alasan) sebelum membuka irisan berikutnya — mencegah jendela habis
  tanpa satu pun area tuntas (pola kerja Everest: 6 irisan, 24 laporan).
- **Validitas CodeHawks**: klaim kabur otomatis ditolak; >85% submisi
  tidak valid = diskualifikasi. Alur dua tingkat: judging komunitas →
  lead judge; argumen rantai-prasyarat ("bug B hanya hidup bila bug A
  ada") harus dinyatakan eksplisit.
- **Bukti sebelum artefak berubah**: dalam kompetisi, tangkap bukti
  (hash, config on-chain, snapshot) di awal — scope dan kode sumber bisa
  berubah/diprivatkan di tengah kontes (terjadi di Azul pada sumber
  prover ZK).

---


## Pola yang terbukti dibayar, 2024–2026

Kelas #1 adalah **presisi**: Cetus $223M (helper overflow rakitan tangan,
konstanta mask salah → pemotongan u256 diam-diam), Balancer V2 ±$120M+
(rounding 8–9 wei yang terakumulasi lewat 65 batchSwap; hidup sejak 2021
melewati 11 audit termasuk Certora), zkLend $9,5M (rounding floor +
inflasi akumulator pasar kosong), Bunni $8,4M (arah rounding berkomposisi
lintas langkah), Resupply ±$10M (inflasi 4626 + rounding LTV ke nol).
Pelajaran mengikat: **audit yang sudah banyak tidak menutup kelas ini**—
cek presisi per jalur dan berkomposisi lintas jalur tetap prioritas
pertama di kode yang memindahkan nilai.

Kelas berikutnya, masing-masing dengan preseden berbayar/terekspoitasi:
- **Validasi oracle & config**: Moonwell (feed rasio diperlakukan sebagai
  USD), Loopscale (jalur verifikasi harga terlewati).
- **Kontrol akses dalam rantai kepercayaan**: KiloEx $7,5M.
- **Reentrancy lintas-kontrak/callback**: GMX v1 ±$40M, Hedgey $45M.
- **Drift pembukuan ganda**: penghitung global vs per-akun menyimpang di
  satu jalur saudara (Alchemix V3, High).
- **Kelengkapan verifikasi**: Movement (tanda tangan diperiksa terhadap
  blob ID terhitung, tapi `blob.id` sendiri tidak pernah diperiksa →
  replay) — cek bahwa SETIAP field yang dipercaya ikut terikat.
- **Divergensi sistem proof & ingest amplifikasi**: klaster Azul (lihat
  modul domain). 16 dari 17 Critical Azul adalah satu root cause
  dekompresi Snappy tanpa batas — magnet duplikat terbesar; diferensiator
  pemenang adalah divergensi proof/derivation + verifikasi config
  on-chain.
- Permukaan 2026 yang diawasi pro: prover/derivation L2, sistem
  intent/solver (ERC-7683; studi arXiv menemukan jalur exhaust likuiditas
  yang profitabel di jembatan intent besar), pool berharga-oracle/
  PropAMM, dan plumbing verifier/restaking (kerugian terbukti KelpDAO
  ±$292M ada di plumbing-nya, bukan math slashing).

---


## Standar per platform (dokumen resmi; diringkas — detail di bawah)

### Immunefi
- Severity **v2.3, 4 tingkat**, tabel terpisah per kategori; klasifikasi
  terutama dari dampak. SC **Critical**= pencurian langsung dana user,
  pembekuan permanen, insolvensi, manipulasi voting governance, minting
  tanpa izin. **High**= pencurian unclaimed yield, pembekuan sementara.
  Tabel program mengalahkan tabel default platform.
- **PoC Web3 wajib kode runnable di fork lokal**; screenshot/pseudocode
  tidak sah. **Menguji di mainnet/testnet publik = ban permanen.**
- Critical umumnya **10% dari dana terdampak langsung**sampai maks
  program; fee platform 10%; "no fix, no pay". Dilarang melebihkan
  severity, placeholder/spam, laporan scanner tanpa dampak, disclosure
  sebelum fix + bayar, multi-akun. Gagal KYC tepat waktu = bayaran
  hangus; KYC per program.

### Bugcrowd
- **VRT = baseline prioritas P1–P5, bukan tabel dolar**; bayaran per
  program; researcher menerima 100%. Brief membawa safe harbor standar
  dan batas otomasi sendiri (contoh resmi maks 5 req/detik) — selalu
  baca brief, bukan asumsi platform. Disclosure hanya dengan izin
  eksplisit lewat opsi submission.

### HackerOne
- **Gold Standard Safe Harbor**untuk riset good faith (tidak mencakup
  infrastruktur pihak ketiga). Disclosure wajib persetujuan formal;
  non-respons ≠ persetujuan; >30 hari menggantung → eskalasi Support.
- Reputasi mulai 100; Resolved/Triaged **+7**, N/A **−5**, Spam **−10**,
  retest +2. Signal/Impact dihitung setelah >3 laporan/bounty tertutup.

### Kontes — Cantina, Sherlock, Code4rena, CodeHawks
- **Cantina**: High 10 poin, Medium 3; rumus duplikat dan aturan jam di
  Playbook Kontes. Plafon grading: rounding murni dan yang butuh admin
  maksimal Low. Semua diskusi temuan hanya di Cantina.
- **Sherlock**: hanya High/Medium; High = kehilangan langsung >1% DAN
  >$10; Medium = >0,01% DAN >$10 atau fungsi inti rusak; likelihood
  diabaikan; duplikat = root cause sama + dampak ≥Medium + jalur valid;
  grup menerima severity tertinggi di grupnya.
- **Code4rena**: 3 tingkat berbasis OWASP, warden + juri bernama,
  laporan publik. Status platform: lihat register belum terverifikasi.
- **CodeHawks (Cyfrin)**: format temuan + bar validitas di tahap alur kita;
  judging dua tingkat (komunitas → lead judge).

### VRP vendor langsung (Meta, Google, Microsoft)
Ikuti formulir & CVD vendor itu sendiri; bidik standar "exceptional"
(PoC otomatis, balasan cepat, tanpa disclosure dini). Google memakai
multiplier kualitas 0,8×–1,2×. Untuk Meta: batasan operator tercatat di
`platforms/bug-bounty.md` dan memori — termasuk penghentian B2; jangan
campuradukkan jalur ini dengan pembukaan kembali apa pun tanpa kata
operator.

---


## Toolchain

Inventaris alat hidup di `~/workspace/tools/TOOLCHAIN-STATUS.md` dan REQUIREMENTS repo — skill ini hanya menunjuk, tidak menyalin daftar yang cepat basi. Cek status alat di sana sebelum hunt; alat belum terpasang mengikuti aturan cek-sebelum-install.


## Anti-pattern (riset hunter + firma + pengalaman sendiri)

- Mengirim output scanner sebagai temuan.
- Melaporkan design choice terdokumentasi / known issue — pelanggaran
  disiplin daftar jangan-lapor.
- Membelah satu root cause menjadi banyak laporan.
- Melebihkan severity/dampak — di Immunefi ini pelanggaran aturan.
- Menguji di mainnet/testnet publik atau menyentuh data user asli.
- Eskalasi tanpa bukti baru, atau dengan memotong definisi kriteria.
- Menganggap audit terdahulu yang banyak berarti kelas presisi tertutup.
- Disclosure sebelum izin/fix+bayar; mengabaikan ekonomi reputasi.
- Mengusulkan ulang kandidat yang sudah terbantah tanpa bukti baru.
- Menganggap skill ini sebagai pembukaan kembali testing.


## Register BELUM TERVERIFIKASI (jangan kutip sebagai fakta)

Dari riset platform: daftar 3 level KYC Immunefi (via mirror
help center); angka kriteria payout Sherlock terkini dan keberlakuan
halaman community-judging lamanya; rentang dolar per level P Bugcrowd
dari panduan pihak ketiga. Dari riset PRO: status wind-down
Code4rena kini punya satu sumber sekunder (riset Zealynx, via
lampiran riset SKILL ini) tapi belum dikonfirmasi ke pengumuman resmi C4 —
tetap di register ini; angka "213 temuan Azul" dari brief awal tidak
cocok dengan indeks publik Immunefi (153 laporan disclosed terhitung di
lampiran riset SKILL ini) — pakai angka indeks; detail internal Spearbit
(LSR/SR/ASR) dibaca via ringkasan DeepWiki atas README portofolio, bukan
README mentahnya; SOP Pashov dibaca via cermin/distilasi yang mengkredit
`pashov/skills` (konsisten di tiga cermin independen), bukan repo mentah.
Lisensi persis beberapa tool (Amass, Nmap, gau, SecLists, Hardhat,
per-binary ProjectDiscovery) belum dicek ke file LICENSE masing-masing.
Verifikasi ke sumber resmi spesifik sebelum mengandalkan angka mana pun.
