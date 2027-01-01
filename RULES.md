# Aturan Main Kami

Aturan ini berlaku di setiap hunt. Kalau aturan program lebih ketat,
ikuti aturan program.

## 1. Scope dulu, berizin saja
- Peta in-scope vs out-of-scope resmi (aset, impacts, exclusion, fee/KYC,
  larangan laporan AI) sebelum menggali. Lead di luar scope ditandai sejak
  awal, tidak digali kecuali rantai ke dampak in-scope terbukti.
- Hanya aset dalam scope, akun/objek canary sendiri, fork/testnet lokal.
  Tidak menyentuh akun/data orang lain, tidak mainnet untuk ekstraksi.

## 2. Alur kita — jangan dibalik urutannya
Triase → scope → recon → mapping → discovery → canary → uji dalam
(+ prove/escalate/chaining) → artefak → validasi → laporan. Detail:
`skills/hunt-methodology/references/alur-kita.md`.
- Triase memilih 1–2 kelas fokus dan rute lebar vs dalam (§8); discovery
  memakai routing jenis input→kelas dan subset metode maks ±40 skor
  permukaan. Administrasi checklist tidak mendahului permukaan/canary.
- Tidak ada uji dalam sebelum canary sendiri siap; tidak ada vonis
  sebelum artefak + kontrol negatif; tidak ada laporan sebelum validasi.
- Chaining hanya dari mata rantai terbukti dan tetap in-scope; scope
  dicek ulang tiap lompatan rantai.
- Macet boleh balik ke mapping/discovery target yang sama; metode
  terblokir dilewati beralasan tertulis. Balik tahap bukan pindah bounty.

## 3. Bukti, bukan klaim
- Membaca bukan mencoba. Metode berstatus dicoba wajib artefak:
  perintah/berkas/angka (log tool/fork, diff saldo, respons canary, sha256).
- Kontrol negatif wajib sebelum vonis terbukti dan sebelum angka reward.
- PoC dijalankan **dua kali** dengan hasil sama sebelum laporan ditulis;
  klaim wajib request/response atau trace persis, bukan parafrase.
- Matriks identitas untuk klaim otorisasi: anon vs login, akun canary
  sendiri vs akun uji kedua, peran rendah vs peran berwenang — sel yang
  tidak diuji ditulis belum diuji, bukan dianggap bersih.
  // BACA SAJA SEMENTARA: uji A/B antar-identitas tidak dieksekusi untuk
  saat ini — hanya dibaca/dipetakan, dicatat belum diuji beralasan, lalu
  lanjut metode lain.
- Kelas fund-loss (direct/indirect/none) tidak melebihi yang dibuktikan PoC.
- Vonis nol hanya untuk metode yang benar-benar dicoba; permukaan terblokir
  dinyatakan terblokir, tidak diklaim bersih. 100% permukaan terjangkau
  bukan audit absolut — celah stateful/fork/auth/private-tracker disebut.

## 4. Gerbang sebelum paket
Tracker repo target sudah diperiksa (Gate 8), prior-art ekosistem publik
dibandingkan (Gate 8X), versi deprecated (Gate 9), rilis yang sedang
dikirim diperiksa (Gate 10), duplikat diri, impacts in scope, mekanik
reward nyata, dan format venue. Paket yang menginap dicek ulang sebelum
kirim.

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
- **Cabut di akhir ronde:** setiap kredensial, token, sesi, API key, dan
  objek uji yang dibuat selama hunt dicabut/dihapus sebelum ronde ditutup,
  dan pencabutannya dicatat. Yang tidak bisa dicabut ditulis apa adanya.

## 8. Triase keterjangkauan sebelum gali dalam
Sebelum recon/uji dalam, uji keterjangkauan permukaan dengan **maks 5
request/cek** (listing resmi terbaca, aset in-scope hidup, permukaan
auth/fork/private terjangkau atau terblokir, ekonomi fee vs reward,
known-issues/tracker dibaca pertama). Hasil triase menentukan rute:
permukaan tidak terjangkau dicatat 0% dan tidak diklaim bersih; jangan
buang jam menggali permukaan yang sejak awal tidak bisa dibuktikan.

## 9. Cara menguji yang tidak merugikan orang
- Hormati rate limit program; pakai header identifikasi bila program
  memintanya; patuhi larangan otomasi program.
- Aliran uang hanya akun canary sendiri, nominal minimal; bila uji
  berhasil, **berhenti dan dokumentasikan** — jangan diulang, jangan
  diambil/dipertahankan hasilnya.
- Tidak ada aksi destruktif ke objek orang lain; uji tulis memakai objek
  sendiri atau uji tanpa mutasi. Retry kegagalan yang sama maks 2 kali,
  lalu catat terblokir dan lanjut metode lain (bukan pindah bounty).

## 10. Batas waktu — jangan terjebak satu lubang
- Recon satu permukaan: 5 menit tanpa sinyal → lewati, catat.
- Satu parameter/invariant: 45 menit tanpa kemajuan terukur → parkir
  beralasan, lanjut antrean berikutnya di target yang sama.
- Validasi temuan bertimer: 30 detik reality check, 2 menit dampak,
  5 menit dedup (Gate 8/8X/9/10), 10 menit kualitas laporan.
Timebox mengatur urutan kerja, bukan memotong bukti: yang belum terbukti
tetap Belum, bukan Mati.

## 11. Delapan pertanyaan gerbang (sebelum tulis/kirim)
1. Aset dan dampaknya benar-benar in-scope menurut listing resmi?
2. Perilaku menyimpang dari yang dirancang, bukan fitur/dokumentasi?
3. PoC dua kali hasil sama + kontrol negatif bersih + artefak ber-hash?
4. Matriks identitas lengkap untuk klaim otorisasi (atau celahnya ditulis)?
5. Dampak terbukti sebesar klaim; kelas fund-loss tidak melebihi PoC?
6. Gate 8 tracker, Gate 8X prior-art, Gate 9 deprecation, Gate 10 rilis
   shipping sudah diperiksa?
7. Bukan duplikat diri dan bukan known-issue publik?
8. Format venue, severity, fee/KYC/submit sudah jelas keputusan operator?
Satu saja "tidak/belum" → belum siap tulis/kirim; perbaiki atau turunkan
vonisnya, jangan ditambal kalimat.

## Penempatan kode

- Kode yang dijalankan tinggal di `scripts/` folder skill pemiliknya;
  `SKILL.md` hanya alur ringkas + routing + perintah menjalankan kode itu.
- Script hanya analisis lokal/artefak/cek (tanpa jaringan ke target);
  keluarannya lead/inventaris, bukan vonis.
- Tiap script wajib punya `self-test` yang jalan dengan data fiktif lokal.

- Materi dari luar tidak dibuatkan seksi/folder bernama sumbernya. Isi
  metode, invarian, kode, atau deskripsinya dilebur ke topik skill yang
  sudah ada; yang ditambah hanya isinya.
