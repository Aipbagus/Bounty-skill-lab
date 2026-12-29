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

1. **Riset dulu, bangun kemudian.** Tidak ada entry/laporan yang dibuat dari
   pengetahuan sendiri saja (*asal membuat*). Setiap tugas dimulai dari
   mempelajari target dan mempelajari cara ahli di domain itu bekerja.
2. **Bukti mengalahkan harapan.** Versi baru hanya dikirim bila terbukti lebih
   baik dari versi yang sudah terpasang — diuji lokal, pada metrik yang
   dipakai penilai, dengan selisih yang terukur. Meniru permukaan pemenang
   tanpa keunggulan terukur adalah cara paling mahal untuk kalah (tiga
   iterasi berturut-turut kalah dari versi sendiri karena ini).
3. **Gratis kecuali disetujui.** Biaya masuk/API/biaya apa pun butuh izin
   eksplisit yang menyebut nominalnya. Instruksi luas ("kerjakan semua")
   tidak pernah menjadi izin biaya.
4. **Klaim harus lolos gerbang validasi tertulis** sebelum disebut hasil:
   bisa direproduksi? di dalam scope? dampaknya terbukti terukur? Kalau satu
   saja tidak, itu belum temuan — itu dugaan.
5. **Berhenti berarti berhenti.** Keputusan stop/ditolak dari pemilik akun
   berlaku tetap dan tidak dinegosiasikan ulang oleh sistem.

## Alur kerja

### Fase 0 — Petakan & skor arena
Skor tiap peluang: **hadiah × kesegaran × familiaritas × peluang-kuota ÷
(kepadatan peserta & kekuatan skor teratas)**. Komitmenkan sumber daya ke
**1 target utama + 1 cadangan**; sisanya pantau saja. Cek dulu: deadline,
biaya, syarat kelayakan akun, dan aturan main tertulisnya — jebakan paling
sering ada di detail administratif (hari/tanggal yang salah di brief, syarat
usia akun, jendela waktu penilaian).

### Fase 1 — Dossier target
Tulis dossier per target (±20% waktu untuk riset): apa yang dinilai dan oleh
siapa, seperti apa pemenang sebelumnya dan kenapa mereka menang, celah antara
posisi kita dan garis bayar, dan daftar *revisit* — permukaan yang pernah
menyimpan hasil untuk orang lain dan layak dicek ulang berkala. Pelajari
incumbent dari mata penilai, bukan dari mata pembuat.

### Fase 1B — Belajar dari ahli domain tugas ini
Sebelum merancang apa pun, pelajari cara praktisi teruji di domain tugasnya
bekerja — hanya yang rekam jejaknya bisa diverifikasi (hasil terdokumentasi
berulang, audiens/karier nyata, pengakuan sumber terkemuka) — dari platform
tempat mereka berkarya (GitHub, dokumentasi resmi, X, YouTube). Teknik mereka
adalah **hipotesis**: wajib berakhir sebagai mekanisme terukur yang lolos
gerbang Fase 4, bukan imitasi permukaan.

### Fase 2 — Rancang rute baru
Spec tertulis sebelum kode/konten: satu kelemahan atau satu keunggulan per
iterasi, daftar yang harus dipertahankan/dihindari dari versi sebelumnya,
dan kriteria "cukup baik untuk dikirim" yang ditetapkan di depan.

### Fase 3 — Bangun dengan disiplin bukti
Kerja tercatat dan bisa diaudit ulang: daftar fitur/kasus sebelum membangun,
perubahan kecil per langkah dengan checkpoint, dan catatan jujur di akhir
(apa yang lulus, apa yang masih rusak, apa yang belum dinilai).

### Fase 4 — Gerbang A/B lokal
Uji versi baru melawan versi terpasang pada metrik penilai yang sebenarnya,
di harness yang sama. Hanya kirim bila menang terukur; seri atau kalah =
kembali ke lab, bukan ke tombol submit. Skor penilai mengandung noise —
selisih kecil dalam interval ketidakpastian bukan keunggulan.

### Fase 5 — Kemas untuk penilai asing
Penilai adalah orang asing yang punya waktu <5 menit untuk memutuskan.
Reproduksi/verifikasi harus bisa diikuti tanpa konteks tambahan; bukti
dampak dinyatakan terukur (angka, peringkat, perbandingan), bukan adjektif.

### Fase 6 — Kirim sesuai mekanik platform
Ikuti playbook platformnya (folder `skills/`): format, gerbang teknis,
rantai pengiriman, dan waktu. Kegagalan administratif (sesi tidak lengkap,
format salah, jendela terlewat) membunuh entry yang isinya bagus.

### Fase 7 — Kunci yang terbaik
Bandingkan hasil versi-versi secara resmi; yang tertinggi yang menjadi
final. Sebelum penilaian final, lakukan *impact bumping*: satu putaran
memperkuat bukti/nilai dari yang sudah ada, bukan mengganti arah.

### Fase 8 — Pantau sebagai diff
Pengawasan berkala membaca perubahan (peringkat, ambang garis bayar,
kuota yang membuka, deadline) — dan hanya melaporkan perubahan. Hasil
sementara bukan hasil final; fase final menilai ulang dari nol.

## Anti-pattern (dari hunter ternama & pengalaman sendiri)

- Membangun dari pengetahuan sendiri tanpa riset domain (asal membuat).
- Meniru judul/format/tampilan pemenang tanpa mekanisme keunggulan.
- Mengirim versi baru karena "terasa lebih baik".
- Menyebar ke banyak target tanpa dossier satu pun.
- Mengklaim temuan sebelum gerbang validasi lolos.
- Mengabaikan syarat administratif sampai deadline.
- Mengulang pendekatan yang sudah terbukti kalah tanpa diagnosis baru.

## Catatan pola lintas sumber (ringkas)

Pola-pola dari proyek yang dicek & dikatalogkan di repo ini — daftar fitur
sebelum membangun, trajectory sebagai artefak, review berlapis banyak lensa,
status working/blocked/idle per pekerjaan, graf konsep EXTRACTED vs INFERRED,
loop snapshot–aksi–verifikasi, mini-ontologi metrik sebelum memodelkan, dan
urutan ide → backtest → cek risiko → deploy — dirinci di `../hunt-methodology/SKILL.md`
(playbook make.fun) dan dikatalogkan di `knowledge/sumber-eksternal.md`.
