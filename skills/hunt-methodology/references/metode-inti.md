# Metode Inti Lintas Arena


---

<!-- sumber: skills/hunt/references/metode-inti.md -->
# Metode Inti — Cara Kerja Bounty Hunter (Berlaku di Platform Mana Pun)

Inti yang tidak terikat platform, disuling dari skill make.fun
(`skills/competitions/make_fun_entries/../hunt-methodology/SKILL.md`) dan dari playbook bug bounty hunter ternama
(HackerOne, Bugcrowd, Intigriti, Immunefi, kontes audit, VRP Google/Meta).
Playbook tiap platform tinggal mengganti mekanik pengiriman & penilaiannya;
metode di bawah ini tetap sama.

## Prinsip yang tidak berubah

1. **Riset dulu, bangun kemudian.**Tidak ada entry/laporan yang dibuat dari
   pengetahuan sendiri saja (*asal membuat*). Setiap tugas dimulai dari
   mempelajari target dan mempelajari cara ahli di domain itu bekerja.
2. **Bukti mengalahkan harapan.**Versi baru hanya dikirim bila terbukti lebih
   baik dari versi yang sudah terpasang — diuji lokal, pada metrik yang
   dipakai penilai, dengan selisih yang terukur. Meniru permukaan pemenang
   tanpa keunggulan terukur adalah cara paling mahal untuk kalah (tiga
   iterasi berturut-turut kalah dari versi sendiri karena ini).
3. **Gratis kecuali disetujui.**Biaya masuk/API/biaya apa pun butuh izin
   eksplisit yang menyebut nominalnya. Instruksi luas ("kerjakan semua")
   tidak pernah menjadi izin biaya.
4. **Klaim harus lolos gerbang validasi tertulis**sebelum disebut hasil:
   bisa direproduksi? di dalam scope? dampaknya terbukti terukur? Kalau satu
   saja tidak, itu belum temuan — itu dugaan.
5. **Berhenti berarti berhenti.**Keputusan stop/ditolak dari pemilik akun
   berlaku tetap dan tidak dinegosiasikan ulang oleh sistem.

## Alur kerja

### Triase — Petakan & skor arena
Skor tiap peluang: **hadiah × kesegaran × familiaritas × peluang-kuota ÷
(kepadatan peserta & kekuatan skor teratas)**. Komitmenkan sumber daya ke
**1 target utama + 1 cadangan**; sisanya pantau saja. Cek dulu: deadline,
biaya, syarat kelayakan akun, dan aturan main tertulisnya — jebakan paling
sering ada di detail administratif (hari/tanggal yang salah di brief, syarat
usia akun, jendela waktu penilaian).

### Scope — Dossier target
Tulis dossier per target (±20% waktu untuk riset): apa yang dinilai dan oleh
siapa, seperti apa pemenang sebelumnya dan kenapa mereka menang, celah antara
posisi kita dan garis bayar, dan daftar *revisit* — permukaan yang pernah
menyimpan hasil untuk orang lain dan layak dicek ulang berkala. Pelajari
incumbent dari mata penilai, bukan dari mata pembuat.

### belajar ahli — Belajar dari ahli domain tugas ini
Sebelum merancang apa pun, pelajari cara praktisi teruji di domain tugasnya
bekerja — hanya yang rekam jejaknya bisa diverifikasi (hasil terdokumentasi
berulang, audiens/karier nyata, pengakuan sumber terkemuka) — dari platform
tempat mereka berkarya (GitHub, dokumentasi resmi, X, YouTube). Teknik mereka
adalah **hipotesis**: wajib berakhir sebagai mekanisme terukur yang lolos
gerbang Validasi, bukan imitasi permukaan.

### Discovery — Rancang rute baru
Spec tertulis sebelum kode/konten: satu kelemahan atau satu keunggulan per
iterasi, daftar yang harus dipertahankan/dihindari dari versi sebelumnya,
dan kriteria "cukup baik untuk dikirim" yang ditetapkan di depan.

### Uji dalam — Bangun dengan disiplin bukti
Kerja tercatat dan bisa diaudit ulang: daftar fitur/kasus sebelum membangun,
perubahan kecil per langkah dengan checkpoint, dan catatan jujur di akhir
(apa yang lulus, apa yang masih rusak, apa yang belum dinilai).

### Validasi — Gerbang A/B lokal
Uji versi baru melawan versi terpasang pada metrik penilai yang sebenarnya,
di harness yang sama. Hanya kirim bila menang terukur; seri atau kalah =
kembali ke lab, bukan ke tombol submit. Skor penilai mengandung noise —
selisih kecil dalam interval ketidakpastian bukan keunggulan.

### Validasi — Kemas untuk penilai asing
Penilai adalah orang asing yang punya waktu <5 menit untuk memutuskan.
Reproduksi/verifikasi harus bisa diikuti tanpa konteks tambahan; bukti
dampak dinyatakan terukur (angka, peringkat, perbandingan), bukan adjektif.

### Laporan — Kirim sesuai mekanik platform
Ikuti playbook platformnya (folder `skills/`): format, gerbang teknis,
rantai pengiriman, dan waktu. Kegagalan administratif (sesi tidak lengkap,
format salah, jendela terlewat) membunuh entry yang isinya bagus.

### Tutup ronde — Kunci yang terbaik
Bandingkan hasil versi-versi secara resmi; yang tertinggi yang menjadi
final. Sebelum penilaian final, lakukan *impact bumping*: satu putaran
memperkuat bukti/nilai dari yang sudah ada, bukan mengganti arah.

### Radar — Pantau sebagai diff
Pengawasan berkala membaca perubahan (peringkat, ambang garis bayar,
kuota yang membuka, deadline) — dan hanya melaporkan perubahan. Hasil
sementara bukan hasil final; fase final menilai ulang dari nol.

## Anti-pattern

- Membangun dari pengetahuan sendiri tanpa riset domain (asal membuat).
- Meniru judul/format/tampilan pemenang tanpa mekanisme keunggulan.
- Mengirim versi baru karena "terasa lebih baik".
- Menyebar ke banyak target tanpa dossier satu pun.
- Mengklaim temuan sebelum gerbang validasi lolos.
- Mengabaikan syarat administratif sampai deadline.
- Mengulang pendekatan yang sudah terbukti kalah tanpa diagnosis baru.

## Catatan pola

Pola-pola dari proyek yang dicek & dikatalogkan di repo ini — daftar fitur
sebelum membangun, trajectory sebagai artefak, review berlapis banyak lensa,
status working/blocked/idle per pekerjaan, graf konsep EXTRACTED vs INFERRED,
loop snapshot–aksi–verifikasi, mini-ontologi metrik sebelum memodelkan, dan
urutan ide → backtest → cek risiko → deploy — dirinci di `../hunt-methodology/SKILL.md`
(playbook make.fun) dan dikatalogkan di `knowledge/sumber-eksternal.md`.

## METODE INTI PRO — deviasi-spek (mesin utama Web3 & kontes)

Metode yang terbukti di audit lapangan dan sejalan dengan
cara firma elit bekerja (Sigma Prime: "sebutkan properti yang harus selalu
berlaku"; Trail of Bits: daftar invariant global + per-fungsi; Trust:
"high bugs come from transcribing an idea into code" — buru divergensi
antara maksud dan kode):

```
BEKUKAN target (commit hash + daftar file in-scope + eksklusi, tertulis)
  → BACA SPEK DULU: docs/ADR/invariants/formulas/threat-model target itu
    sendiri + known-issues program → susun DAFTAR JANGAN-LAPOR
    (design choice terdokumentasi + known issues + temuan audit terdahulu)
  → TULIS INVARIANT target: properti yang tak boleh rusak, per area
  → BACA KODE baris demi baris per area; untuk tiap invariant, periksa
    SETIAP situs tulis yang bisa melanggarnya (guard-lifting ala Pashov)
  → TELUSURI aliran nilai sampai BATAS TERUKUR: siapa mengukur penerimaan
    aktual vs siapa percaya angka dari pemanggil/return value lawan
  → Kandidat = deviasi konkret kode↔spek yang bisa dieksploitasi pengguna
    tanpa privilese menuju dampak dalam daftar impact program
  → GERBANG VALIDASI → PoC → laporan standar firma
```

Aturan turunan yang mengikat:
- **Pin atau tidak sama sekali.**Audit selalu pada commit persis yang
  dinyatakan program; perbedaan versi = perbedaan kesimpulan (Everest:
  pola Azul sudah mati di pin kompetisi — memeriksa versi lain akan
  menghasilkan "temuan" palsu).
- **Spek target mengalahkan pola umum.**Checklist kelas bug hanya
  hipotesis; yang memutuskan adalah invariant tertulis target itu.
- **Daftar jangan-lapor dibuat SEBELUM membaca kode**, dari ADR/design
  docs, known issues, dan laporan audit terdahulu di repo — melaporkan
  design choice terdokumentasi adalah cara tercepat ditutup tanpa bayar
  (XOXNO ADR-0022, Everest KI-02…57).
- **Dua pass minimum untuk area kritis**(standar OpenZeppelin/Sigma
  Prime): pass kedua independen, mata segar, sebelum kandidat disebut
  valid. Dalam praktik kita: subagen area terpisah + sintesis induk yang
  menyaring silang antar-area (lead lintas-area L1 XOXNO lahir begitu).
- **Skrip deploy tetap in-scope**(Pashov): skrip deployment menetapkan
  argumen konstruktor, menyerahkan kepemilikan, dan menyemai state — ia
  kode yang ditulis target, bukan dependensi luar.

### Sembilan lensa Pashov (jalankan per area, di atas satu bacaan penuh)

1. **Presisi math**— arah rounding, kehilangan presisi, tepi mulDiv,
   ketidakcocokan skala, math share/rate.
2. **Kontrol akses**— asumsi pemanggil tiap pengubah state; guard hilang
   atau tautologis; jalur init; graf peran.
3. **Keamanan ekonomi**— aliran nilai vs insentif; kombinasi yang bisa
   diekstrak; akuntansi fee/reward; aksi berharga-oracle.
4. **Jejak eksekusi**— urutan panggilan nyata ujung-ke-ujung; delta state
   per langkah; urutan check-then-effect.
5. **Invariant (guard-lifting)**— definisikan yang harus selalu benar,
   lalu audit SETIAP penulisnya, bukan invariant-nya saja.
6. **Periferi**— tepi integrasi: token, oracle, router, receiver,
   callback — "kode yang tidak ditulis target."
7. **Prinsip pertama**, 8. **Asimetri**(siapa bisa mencelakai vs siapa
   menanggung; ketimpangan privilese/dampak; asimetri griefing),
   9. **Batas**(nol, maks, pertama, terakhir, state kosong).
Plus alat pikir: Feynman (jelaskan sederhana atau belum paham), Sokratik,
Inversi (anggap eksploitasinya ada; mundur dari sana). Dan diffing jalur
saudara: dua jalur yang seharusnya simetris (repay vs force-repay vs
likuidasi; supply vs strategy-supply) dibandingkan baris demi baris —
pola Critical Injective dan Alchemix V3 (jalur `_forceRepay` tidak
memperbarui penghitung global) lahir dari ketidak-simetrisan begini.

### Standar firma yang kami pakai

- **Lifecycle**: bekukan commit + scope tertulis → walkthrough threat
  model → familiarisasi (docs + jalankan test suite target + satu bacaan
  menyeluruh + saringan tool untuk bug dangkal) → review manual adalah
  60–80% upaya, tiap area ada pemiliknya → temuan dicatat berkelanjutan,
  Critical dieskalasi segera → lapisan QA internal (pass kedua independen)
  → laporan → **fix review**: tiap perbaikan diverifikasi terhadap temuan
  asal DAN diperiksa regresinya (OpenZeppelin: satu putaran, tiap fix PR
  sendiri).
- **Threat model per-fungsi**untuk fungsi kritis (format Zellic): untuk
  tiap input yang bisa dikendalikan pihak luar — **Control**(siapa
  mengendalikan), **Constraints**(batasan yang diperiksa), **Impact**
  (apa yang rusak bila lolos).
- **Grading dua sumbu, selalu tertulis**: Impact dan Likelihood dinilai
  terpisah, tidak pernah satu skor firasat (Zellic/ChainSecurity-OWASP).
  Plafon firma: **rounding murni maksimal Low**walau bisa diulang tanpa
  batas; **yang butuh aksi admin maksimal Low**(Cantina). Severity akhir
  = irisan dua sumbu dengan plafon itu dan tabel program.
- **Kelas review Zellic**sebagai urutan periksa: kesalahan koding →
  logika bisnis → risiko integrasi → kematangan kode — termasuk
  **mengaudit speknya sendiri**(spek yang salah adalah temuan desain,
  bukan alasan membebaskan kode).
- **Retro tiap engagement**(OpenZeppelin): pola bug dan pelajaran baru
  dicatat kembali ke skill/dossier — sistem yang belajar, bukan ingatan.

---


## Sistem operasi hunter papan atas (sintesis riset)

```
SKOR target (scope × kesegaran × familiaritas × bayar/respons ÷ kepadatan)
  → DOSSIER (bisnis, peran, data mahkota, teknologi, riwayat disclosed)
  → PETAKAN luas SEKALI (Haddix) → daftar fitur menurut nilai × kompleksitas
  → UJI dalam, per fitur, SATU kelas kelemahan, dibatasi waktu (Jobert/Katie)
  → RANGKAI temuan kecil menjadi dampak besar; daftar revisit (DeVoss/Rosén)
  → BUKTIKAN di akun sendiri / fork lokal saja, terkuantifikasi, harm minimal
  → LAPOR untuk triager asing: repro <5 menit; balas triase <1 hari kerja
  → DIFF & PANTAU target yang sama (kode/scope/JS baru) dan ulangi
```

Angka jangkar: IDOR naik +29% YoY dan prompt injection +540% (HackerOne
2025, sekunder terdokumentasi). Satu bypass yang diterapkan ke seluruh
permukaan yang sudah dikenal pernah bernilai $180k (DeVoss). Immunefi:
tanpa PoC = tanpa bayaran. Median Critical Immunefi hanya **$20K**vs
rata-rata $114K (riset Immunefi, 593 program 2021–Feb 2026) — bayaran
besar itu ekor distribusi, bukan norma; kalibrasikan ekspektasi Triase
dengan itu.

---


## Urutan penemuan yang berlaku — saringan pembunuh di depan, invariant sebagai mesin

Bunuh target dan lead sedini mungkin dengan bukti murah; waktu dalam hanya
untuk permukaan yang lolos saringan; penemuan dibuktikan dengan invariant +
state nyata, bukan banyaknya lead.

**Gerbang 0 — saringan pembunuh (maks 2 jam, sebelum dossier penuh dan
sebelum register lead dibuka).**Empat cek, gagal satu = berhenti, catat
satu baris, pindah:
1. **Dana di jalur**≥ ambang severity terbayar terendah program, diverifikasi
   hari ini. Di bawah ambang = berhenti.
2. **Keterjangkauan**: jalur in-scope benar-benar aktif di deployment
   beredar; delta dorman/belum teraktivasi = pantau, bukan audit.
3. **Dinding prior-art**: audit firma terakhir atas pin/permukaan persis,
   past-bounties, tracker tim, disclosed. Permukaan yang baru diaudit ulang
   ≤6 bulan atas pin persis atau berdinding ratusan entri ditolak sebagai
   irisan. Tulis-ulang policy, enumerasi scope, dan delta pengerasan bukan
   permukaan baru. Delta segar hanya pemicu Gerbang 0, bukan pemicu audit.
4. **Kelas terbukti dibayar di program ini**dari disclosed/past-bounties;
   irisan dipilih mengikuti peta itu, bukan kesegaran delta.

**Sesudah lolos:**hari 1 threat model invariant ekonomi/otorisasi/liveness
dalam bahasa manusia (8–20, kelas fund-loss per invariant) + state deployment
nyata vs asumsi kode (proxy→impl, owner/peran, oracle, parameter, status
initialized/paused, catat blok) + diff rilis/commit dan taint radiusnya;
gerbang akun/KYC/reputasi/fee diputuskan di sini. Hari 2–4 kampanye invariant
stateful: handler Foundry (aktor 3–5, bound, ghost variable), smoke
runs=64/depth=32 lalu runs≥256/depth≥100 di latar, revert rate >80% berarti
perbaiki handler; invariant yang sama di Echidna/Medusa assertion mode sebagai
mesin kedua, satu kampanye berat pada satu waktu. Review manual mengikuti
taint radius dan daftar invariant, bukan membaca seluruh codebase;
differential testing bila ada pembanding; property stateless untuk fungsi
murni. Lane Web2: akun canary A/B dibuka sebelum audit, matriks IDOR/BOLA
endpoint × aktor × metode × ID atas objek canary sendiri.

**Definisi funnel seragam:**lead = anomali terhadap invariant/spesifikasi
yang belum terbukti (kontrol terkonfirmasi bukan lead); kandidat = lolos
pertanyaan pembunuh dan layak PoC; tervalidasi = PoC runnable + kontrol
negatif; layak paket = lolos Gate 8/8X/9/10 + severity berreward. Ledger jam
per target per fase wajib. Kandidat di bawah ambang reward dicatat, tidak
dipaket, fee tidak dibayar. Vonis nol wajib menyebut kampanye yang
dijalankan (invariant, runs/depth, revert rate, state yang dicek) — nol
tanpa kampanye berarti belum mengaudit. Batas target: 3–5 hari, maks
3 irisan; irisan tanpa anomali sesudah kampanye + review taint radius ditutup.

---
