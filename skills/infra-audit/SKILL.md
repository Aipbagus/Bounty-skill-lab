---
name: infra-audit
description: >-
  Audit infra: aset/DNS, CI/CD, edge/cache, DoS. Muat saat target infrastruktur.
---

# Arena Edge, Domain & Infra

Permukaan di luar aplikasi itu sendiri: proxy dan cache di depannya,
domain dan DNS-nya, penyimpanan cloud-nya, dan pipa build yang
mengirimnya. Model kepercayaan dan bukti yang dibutuhkan berbeda dari
API biasa — karena itu bagian ini berdiri sendiri (saran taksonomi API
berbayar, 4 Des 2026). Setiap kelas memuat alur uji, tool (toolchain
terpasang kami), dan contoh nyata bila tersedia dari korpus
bugbounty.wiki (dibaca 4 Des 2026; angka wiki di bawah per tanggal
itu). Pendalaman per kelas — cara kerja seharusnya, pola berhasil,
jalur uji per tahap, pola pertahanan sudut auditor — ada di berkas
detail yang dirujuk tiap kelas dan didaftar di akhir dokumen; buka
berkasnya saat menguji atau menulis rekomendasi kelas tersebut.

**Tool dasar infra:** subfinder + Amass (enumerasi subdomain), dnsx
(resolusi & record DNS), naabu (port), httpx (probing HTTP), Nmap
(identifikasi layanan), katana + gau (URL aktif & historis), nuclei +
template (lead miskonfigurasi/CVE), ffuf (konten tersembunyi).

## Permukaan

1. **Edge, proxy & cache** — CDN, reverse proxy, load balancer, cache
   bersama.
2. **Domain, DNS, cloud & aset eksternal** — DNS, subdomain, bucket
   penyimpanan, lingkungan nonproduksi, layanan pihak ketiga.
3. **CI/CD & rantai pasok** — workflow build, runner, dependensi,
   artefak rilis, signing.

## Kelas

### 24. Request smuggling & ketidaksepakatan parser

- **Permukaan:** edge/proxy. **Wiki:** 394 laporan, median $1.000,
  top $36k.
- **Bentuk umum:** framing berbeda antar-hop (Content-Length vs
  Transfer-Encoding); normalisasi header berbeda; interpretasi
  protokol berubah saat translasi HTTP/2→1.1.
- **Severity:** Rendah–Kritis. Naik: respons salah rute ke pengguna
  lain, pelanggaran auth, efek lintas pengguna. Anomali status saja
  menurunkan.
- **Bukti minimum:** topologi hop yang diketahui, perbedaan
  interpretasi yang dikonfirmasi secara aman, korelasi log, batas
  efek yang teramati.
- **Alur uji:** 1) Kenali rantai hop dari header respons (Via,
  Server, header CDN) dan perilaku error. 2) Uji ketidaksepakatan
  framing pada endpoint uji dengan pasangan request yang dirancang
  membedakan interpretasi CL vs TE (dan varian obfuscation TE) —
  mulai dari deteksi berbasis waktu/status, bukan peracunan.
  3) Untuk HTTP/2: uji translasi downgrade (header semu, CL yang
  disuntikkan). 4) Bila perbedaan terkonfirmasi, buktikan efek
  terkecil yang aman (respons tertukar pada koneksi uji sendiri).
  5) Catat topologi dan batas efek; jangan meracuni antrean pengguna
  lain di luar yang diizinkan program.
- **Tool:** skrip Python socket mentah (kontrol byte penuh — tool
  proxy biasa menormalkan request dan merusak uji), ZAP untuk konteks
  aplikasi.
- **Pola terbukti (korpus):** kategori teknik smuggling (307): dasar
  CRLF 28, diskrepansi parser 25, keanehan whitespace & akhir baris
  header 22, penyelundupan ke protokol lain 20, desync sisi klien 19.
  Urutan yang terbukti: uji injeksi header (CRLF) yang lebih sederhana
  dulu sebelum smuggling; respons 504 yang tertunda adalah indikator
  desync yang berguna. Halaman kelas wiki memuat jalur baca dari
  deteksi CL.TE/TE.CL klasik sampai varian HTTP/2.
- **Di sistem kita:** WEB2-ANNEX famili 11 (termasuk varian
  HTTP/2→1.1).
- **Detail:** `references/edge-cache.md`, bagian kelas 24.

### 25. Cache poisoning & deception

- **Permukaan:** edge/cache. **Wiki:** 243 laporan, median $1.000,
  top $9.700; teknik web cache deception sedang tren naik ×2,4.
- **Bentuk umum:** cache key kehilangan dimensi identitas (respons
  personal tersaji ke publik); input tak terwakili di key memengaruhi
  respons bersama; deception: URL mirip statis membuat respons privat
  ter-cache.
- **Severity:** Rendah–Tinggi. Naik: konten/data lintas pengguna yang
  persisten. Turun: hanya respons milik sendiri, TTL sangat singkat.
- **Bukti minimum:** dua konteks uji, bukti cache hit/miss, respons
  harapan vs aktual, TTL/cakupan yang diketahui.
- **Alur uji:** 1) Kenali perilaku cache dari header (Age, X-Cache,
  CF-Cache-Status) dan pengulangan request identik. 2) Poisoning:
  kirim request dengan input tak terwakili di key (header tak lazim,
  parameter, delimiter) yang mengubah respons; minta ulang tanpa
  input itu — apakah respons berubah untuk semua? 3) Deception:
  bangun URL halaman privat + akhiran mirip berkas statis
  (/account/settings;.css, /x.jpg) dan periksa apakah respons privat
  ter-cache dan bisa diambil tanpa sesi. 4) Buktikan dengan konteks
  uji kedua (tanpa sesi / sesi lain). 5) Catat TTL dan cakupan.
- **Tool:** curl + skrip Python (kontrol header penuh), dua sesi
  browser; httpx untuk survei header cache lintas subdomain.
- **Contoh nyata:** pola korpus deception — respons halaman akun
  ter-cache karena path berakhiran ekstensi statis, lalu bisa diambil
  siapa pun selama TTL; poisoning klasik lewat header yang tidak masuk
  cache key (X-Forwarded-Host) mengubah tautan di respons bersama.
  Contoh bernama di wiki: endpoint PURGE Varnish yang menerima
  permintaan dari klien mana pun tanpa autentikasi atau batasan IP.
- **Pola terbukti (korpus):** kategori teknik cache (218): poisoning
  Host/forwarded-host 32, penemuan header tak-terkunci 26, deception
  via URL terkraf 22, caching halaman error/404 15, endpoint
  internal/debug 12. Disiplin yang ditekankan korpus: pakai
  cache-buster unik di SETIAP uji agar tidak meracuni pengguna asli —
  kesalahan pemula tersering di kelas ini; ekstensi eksotis seperti
  .avif pernah melewati aturan perlindungan deception.
- **Di sistem kita:** famili 15 (cache bersama: poisoning &
  deception).
- **Detail:** `references/edge-cache.md`, bagian kelas 25.

### 26. Eksposur aset, secrets & konfigurasi

- **Permukaan:** cloud/aset eksternal. **Wiki:** information
  disclosure 7.258 laporan (median $560, top $100k); leaked secrets &
  credentials 770 / $1.000 / $50k; security misconfiguration 1.258 /
  $1.000 / $30k.
- **Bentuk umum:** bucket penyimpanan publik; secret di artefak publik
  (repo, bundle JS, sourcemap); endpoint debug/admin terbuka;
  lingkungan staging/dev yang terhubung ke data produksi; direktori
  listing dan berkas backup terekspos.
- **Severity:** Rendah–Kritis — ditentukan hak yang diberikan secret
  dan sensitivitas datanya, bukan oleh "terekspos"-nya. Stack trace dan
  banner versi saja biasanya informational.
- **Bukti minimum:** kepemilikan aset (in-scope), bukti exposure
  tersunting, hak/sensitivitas yang diketahui — tanpa memakai secret
  melampaui pembuktian minimal yang diizinkan program.
- **Alur uji:** 1) Inventarisasi aset dari scope: subdomain
  (subfinder/Amass), bucket kandidat (nama perusahaan/produk + pola
  penyedia), repo publik, bundle JS + sourcemap. 2) Periksa akses
  anonim per aset: listing, baca objek penanda, halaman debug/status.
  3) Untuk secret yang ditemukan: identifikasi jenis dan haknya dari
  dokumentasi penyedia; buktikan berlaku dengan panggilan identitas
  paling ringan yang diizinkan (whoami), jangan melangkah lebih jauh.
  4) Periksa lingkungan nonproduksi: apakah staging memakai
  data/credential produksi? 5) Sunting semua bukti.
- **Tool:** subfinder, Amass, httpx, katana (bundle/sourcemap), gau
  (URL historis termasuk berkas backup), nuclei template exposure.
- **Contoh nyata (wiki):** kelas leaked secrets — kunci API aktif di
  repo/bundle publik adalah bentuk terseringnya; info disclosure
  bernilai saat datanya sendiri sensitif, bukan saat hanya
  membocorkan versi. Kasus bernama:
  token GitHub dengan akses tulis ke repositori inti Homebrew
  terekspos di variabel lingkungan instans Jenkins yang dapat diakses
  publik — pemberi akses commit ke Homebrew dalam 30 menit.
- **Pola terbukti (korpus):** kategori teknik rahasia (416): berkas JS
  & rahasia sisi klien 66, repo publik & dorking 55, dekompilasi
  aplikasi mobile 37, kunci SaaS/integrasi pihak ketiga 26, berkas
  env/konfigurasi 20. Pelajaran berulang: rahasia yang dihapus dari
  kode sering tetap berlaku karena tidak pernah dirotasi — periksa
  riwayat commit, dan validasi cakupan kunci (list bucket/repo)
  sebelum melapor. Sisi konfigurasi (korpus miskonfigurasi, 1.286
  teknik): konsol & layanan manajemen terekspos 164, bucket
  penyimpanan cloud publik 122, kredensial bawaan pada panel admin
  86; bypass terbukti: mengirim email sebagai domain target dari akun
  pribadi di penyedia yang tercantum dalam record SPF target, dan
  mengakses alamat origin langsung untuk melewati CDN/WAF; urutan
  murah yang disarankan korpus: periksa record DNS/email (SPF, DKIM,
  DMARC) dan wizard penyiapan yang tertinggal (Jenkins, WordPress)
  lebih dulu.
- **Di sistem kita:** famili 18 (eksposur aset eksternal & provenance
  rilis).
- **Detail:** `references/aset-dns.md`, bagian kelas 26.

### 27. Subdomain takeover & dangling DNS

- **Permukaan:** DNS. **Wiki:** 492 laporan, median $500, top $10k.
- **Bentuk umum:** CNAME menunjuk layanan yang sudah dilepas (hosting,
  SaaS, bucket) dan bisa diklaim ulang; DNS record yatim sesudah
  migrasi.
- **Severity:** Rendah–Sedang; naik bila subdomain dipercaya alur
  sensitif (cookie scope induk, OAuth redirect, email/SPF). DNS
  menggantung **tidak otomatis** berarti takeover — buktikan klaim
  resource benar-benar mungkin sebelum melapor.
- **Bukti minimum:** rantai DNS, status resource di penyedia, bukti
  klaim aman (halaman penanda milik sendiri) sesuai aturan program —
  banyak program melarang klaim penuh; ikuti aturan mereka.
- **Alur uji:** 1) Enumerasi subdomain dan kumpulkan record CNAME.
  2) Untuk tiap CNAME ke layanan pihak ketiga, periksa sidik jari
  layanan yang dilepas (pesan error khas "no such app/bucket/site").
  3) Verifikasi di penyedia apakah nama itu benar-benar bisa
  didaftarkan ulang — tanpa mendaftar dulu bila program melarang.
  4) Nilai konteks kepercayaannya (cookie, redirect, email).
  5) Laporkan dengan rantai DNS lengkap dan status klaim.
- **Tool:** subfinder/Amass (daftar subdomain), dnsx (record +
  resolusi massal), httpx (sidik jari respons).
- **Contoh nyata:** pola korpus tersering — subdomain pemasaran
  menunjuk halaman layanan yang sudah dihapus dan bisa diklaim ulang
  dalam menit; nilainya naik saat subdomain itu berada di bawah
  domain yang memegang cookie sesi induk. Tidak ada kategori teknik
  baru yang terindeks pada pembacaan korpus 4 Des 2026 — pola di atas
  tetap yang terbukti.
- **Detail:** `references/aset-dns.md`, bagian kelas 27.

### 28. CI/CD & integritas rantai pasok

- **Permukaan:** build/release.
- **Bentuk umum:** input tak tepercaya (judul PR, nama branch, isi
  issue) masuk job berotoritas; izin runner/token berlebih;
  dependensi/artefak tak terverifikasi (typosquatting, dependency
  confusion); provenance/signing rilis tidak ditegakkan.
- **Severity:** Sedang–Kritis. Naik: kemampuan memengaruhi rilis
  tepercaya atau mencuri kredensial build. Konfigurasi longgar tanpa
  jalur ke aset penting menurunkan.
- **Bukti minimum:** definisi workflow, asal input, identitas dan izin
  job, hubungan ke artefak/rilis, validasi non-destruktif.
- **Alur uji:** 1) Baca definisi workflow dari repo publik target:
  pemicu, input yang masuk (judul/branch/komentar), izin token, secret
  yang tersedia. 2) Petakan jalur input tak tepercaya → konteks
  eksekusi (skrip, template, nama berkas). 3) Periksa provenance
  rilis: apakah artefak ditandatangani dan diverifikasi konsumen?
  4) Buktikan dengan PR/issue uji pada repo sendiri yang meniru pola
  (bukan pada repo target) atau analisis statis yang konklusif;
  eskalasi hanya sesuai aturan program.
- **Tool:** pembacaan manual workflow + `git` (klon publik); analisis
  dependensi dari manifes (package-lock/go.mod) target.
- **Catatan:** sebagian besar program Web2 tidak membayar kelas ini
  kecuali jalurnya terbukti; di Web3 ia muncul sebagai risiko
  deployment (kunci deployer, pipa upgrade) — nilai dengan kacamata
  governance berkas 01.
- **Contoh nyata:** contoh bernama di wiki: pip dengan
  --extra-index-url — resolusi dependensi tidak memprioritaskan indeks
  privat di atas PyPI dan memilih versi tertinggi lintas indeks,
  sehingga paket penyerang dengan nomor versi lebih tinggi yang
  terpilih.
- **Pola terbukti (korpus):** dari halaman RCE wiki: dua bentuk CI
  yang terbukti berulang — workflow pull_request_target yang
  me-checkout dan menjalankan head PR dari fork, dan interpolasi teks
  PR/issue (judul, nama branch, pesan commit, komentar) langsung ke
  perintah shell. Keduanya mengubah kontribusi luar menjadi eksekusi
  dengan token repo.
- **Detail:** `references/cicd-dos.md`, bagian kelas 28.

### 29. Denial of service (lintas permukaan)

- **Permukaan:** semua. **Wiki:** 3.979 laporan, median $625, top
  $15k.
- **Bentuk umum:** pemrosesan tak terbatas (regex, dekompresi, query
  tanpa batas); antrean macet; crash parser; amplifikasi lewat fitur
  sah.
- **Severity:** Rendah–Sedang umumnya; naik bila satu permintaan
  murah menjatuhkan layanan lama atau mengunci dana (di Web3 lihat
  kelas 10, berkas 01). Hampir semua program membatasi DoS: uji hanya
  seizin aturan, dengan beban minimal yang membuktikan mekanisme —
  jangan pernah membebani layanan aktif.
- **Bukti minimum:** mekanisme + biaya asimetris terukur pada beban
  kecil, batas dan durasi efek, jalur pemulihan.
- **Alur uji:** 1) Identifikasi operasi mahal yang bisa dipicu input
  kecil (pencarian tanpa batas, konversi berkas, regex atas input,
  query GraphQL dalam). 2) Ukur biaya pada skala kecil yang aman
  (waktu respons vs ukuran input, beberapa titik). 3) Ekstrapolasi
  dengan jujur sebagai batas yang didukung bukti — jangan menembak
  beban besar untuk "membuktikan". 4) Catat jalur pemulihan dan apakah
  efeknya persisten.
- **Tool:** skrip Python (pengukuran waktu), ZAP; untuk GraphQL: query
  kedalaman bersarang manual.
- **Contoh nyata:** pola korpus — satu query pencarian tanpa batas
  halaman mengembalikan jutaan baris; nilai kelas ini hampir selalu di
  mekanisme asimetrisnya, bukan di volume serangannya.
- **Pola terbukti (korpus):** volume terbesar kedua tetapi nilai
  kecil; bentuk DoS yang
  terbukti dibayar lebih baik adalah yang tercache (halaman error
  tercache untuk semua pengunjung, kelas 25) atau yang mengunci
  layanan bernilai, bukan banjir permintaan mentah.
- **Detail:** `references/cicd-dos.md`, bagian kelas 29.

## Varian pendalaman (oracle canary, lab I-041–I-046)

- **Cache input tak terkunci & Host-ignoring key (kelas 25):**
  header/parameter pengubah respons di luar kunci cache; kunci
  hanya-path meracuni lintas-vhost (Pingora). Selalu cache-buster
  milik sendiri.
- **Cache internal framework (kelas 25):** parameter internal pengubah
  tipe respons tak terkunci di cache framework (Top-10 2025 #7),
  bukan hanya CDN.
- **Desync tunnel Upgrade + obfuskasi TE (kelas 24):** proxy
  passthrough mentah tanpa 101 backend melewati ACL/WAF; buktikan
  hanya pada antrean canary sendiri.
- **HTTP/2 CONNECT (kelas 24/17):** primitif SSRF/pindai internal yang
  dilewatkan cek SSRF HTTP/1 (Top-10 2025 #9).
- **Cache CI job-rendah → job-rilis (kelas 28):** cache bersama tak
  bertanda tangan dipulihkan job pemegang token publikasi; buktikan
  di replika sendiri.
- **Takeover × cookie parent (kelas 27/19):** subdomain menggantung
  menerima cookie sesi berdomain parent; bukti sesi sendiri, laporkan
  segera, lepaskan klaim.

## Catatan hunt infra

- Dua permukaan yang paling mudah terlupa (saran API): **worker/
  webhook sesudah respons HTTP** (otorisasi asinkron — dinilai di
  berkas 02 kelas 15) dan **updater/installer sesudah aplikasi
  terpasang** (dinilai di berkas 04).
- Aset nonproduksi (staging, dev, demo) sering in-scope sebagai domain
  tetapi datanya produksi — periksa kebijakan program soal lingkungan
  mana yang dihitung.

## Pendalaman ronde 2 — deception pasif & kelas tipis edge

Triase deception pasif sebelum probe aktif (banner umpan, layanan tak
masuk akal, objek tanpa fungsi bisnis; indikator lemah bukan vonis,
tersangka dikarantina dari permukaan hunt), watermark canary
provenans lewat ekspor/log, revalidasi cache privat sesudah
pencabutan (304 sesudah cabut = temuan), kesepakatan parser sebelum
efek samping, SPF/DKIM/DMARC domain sendiri, bucket/presigned +
artefak ekspor sesudah cabut, cache CI + provenans artefak,
amplifikasi DoS terukur terbatas pada aset sendiri. Lab I-100–I-107.

## Pendalaman ronde 7 — edge/cache/updater

Cache self-poison/revision affinity, subdomain trust-correlation,
0.CL/client desync koneksi sendiri, updater verify-race/verified
tuple, FFI parser fuzz/cursor concordance. Lab A-463–A-465,
A-468–A-469, I-222–I-225.

## Pola HuntKit ronde 3

Audit per modul: impor traffic HAR/Burp teredaksi ->
template endpoint + petunjuk parameter, antrean draf terkunci host
(header kredensial hanya boleh dihapus, operator yang mengirim)
A-502..A-503; tambang secrets/endpoint JS keluaran teredaksi, fase
scan aktif cek scope ulang, konfigurasi berlapis + workspace
dedupe/atomik/join aman I-249..I-251; approval fingerprint persis +
engagement allow/deny/max_risk, audit append-only tanpa rahasia,
rencana uji confirm/refute berbukti L-212..L-214; kirim cloud
approval hash teks persis F-124.

## Detail Files

- `~/workspace/custom-skills/hunt/references/edge-cache.md` — kelas
  24 dan 25 mendalam: cara kerja seharusnya, pola berhasil yang
  dicari, jalur uji per tahap (pembingkaian CL/TE, translasi
  HTTP/2→1.1, penulisan header respons, tautan dari header Host,
  penyambungan byte sisa; penentuan cacheability, pembentukan cache
  key, penyajian entri, invalidasi/PURGE, endpoint internal lewat
  cache) masing-masing dengan seharusnya/pola/variasi uji terkontrol,
  dan pola pertahanan sudut auditor. Buka dengan `muse.read` saat
  menguji smuggling/desync atau cache, atau menulis rekomendasi
  perbaikan kelas 24/25.
- `~/workspace/custom-skills/hunt/references/aset-dns.md` — kelas
  26 dan 27 mendalam: cara kerja seharusnya, pola berhasil yang
  dicari, jalur uji per tahap (distribusi artefak ke klien/perangkat,
  commit dan riwayat repo publik, akses penyimpanan cloud publik,
  penyajian berkas web root, konsol/endpoint tanpa autentikasi;
  pembuatan record, penghentian layanan, klaim/verifikasi custom
  domain, rujukan domain eksternal, pewarisan kepercayaan subdomain)
  masing-masing dengan seharusnya/pola/variasi uji terkontrol, dan
  pola pertahanan sudut auditor. Buka dengan `muse.read` saat menguji
  eksposur aset/secrets/konfigurasi atau subdomain takeover, atau
  menulis rekomendasi perbaikan kelas 26/27.
- `~/workspace/custom-skills/hunt/references/cicd-dos.md` — kelas
  28 dan 29 mendalam: cara kerja seharusnya, pola berhasil yang
  dicari, jalur uji per tahap (pemicu workflow, checkout/eksekusi PR,
  interpolasi input ke shell, secret/token job, resolusi
  dependensi/rilis artefak; parsing input, validasi regex, koneksi/
  frame protokol, gas/loop tak terbatas, query tanpa paginasi)
  masing-masing dengan seharusnya/pola/variasi uji terkontrol, dan
  pola pertahanan sudut auditor. Buka dengan `muse.read` saat
  mengaudit workflow/rantai pasok atau mengukur mekanisme DoS, atau
  menulis rekomendasi perbaikan kelas 28/29.

## Pola ECC (affaan-m/ECC, MIT — ditulis ulang)
Konfigurasi agen adalah permukaan eksekusi: hooks, MCP, izin, env,
dan berkas instruksi dipindai seperti kode; skill pihak ketiga
adalah artefak supply-chain yang ditinjau dan di-pin sebelum
dipasang, tidak pernah dari unggahan ulang tak resmi. Peta
trifecta mematikan per alur agen (data privat + konten tak
tepercaya + kanal keluar dalam satu runtime) dan putus satu
kakinya. Lab I-252..I-254.

## Pendalaman 28 Des 2026 — CI cache lintas ref (lab I-260)

- **I-260 restore-keys fallback:** ref asing panaskan cache prefix sama, build protected memakai fallback; terbukti bila artefak penanda asing dikonsumsi. Kontrol: exact key + hash lockfile.

## Pendalaman ronde 2b 28 Des 2026 — epoch, 0-RTT, MCP roots

- **Admission webhook timeout fail-open:** Aset/input: cluster lokal, validating webhook canary sengaja lambat melewati timeout saat admission workload penanda. Kontrol negatif: webhook menjawab cepat menolak workload yang sama. Vonis: TERBUKTI bila workload terlarang tetap admitted saat timeout (failurePolicy longgar); tidak terbukti bila timeout menolak/menunda admission. Batas izin: cluster lokal/namespace canary sendiri.
- **HTTP/3 QPACK header differential:** Aset/input: proxy HTTP/3 + backend canary sendiri, header duplikat/kasus campuran yang ter-decode beda di proxy (ACL) vs backend (otorisasi). Kontrol negatif: header tunggal kanonis memberi keputusan sama di dua lapisan. Vonis: TERBUKTI bila proxy mengizinkan berdasar nilai satu dan backend bertindak berdasar nilai lain pada resource canary; tidak terbukti bila salah satu lapisan menolak duplikat. Batas izin: proxy/backend canary sendiri atau scope tertulis, tanpa desync antrean pihak lain.

## Metode per tool 28 Des 2026 — amass dimaksimalkan (lab I-263–I-265)

- **I-263 ASN/blok IP → host di luar daftar subdomain:** reverse mapping organisasi
  menemukan host in-scope yang tak ada di daftar awal, kepemilikan terverifikasi.
  Kontrol: IP tetangga bukan milik target tidak diklaim.
- **I-264 Sertifikat SAN liar:** nama di SAN yang tak ter-resolve ditelusuri;
  vonis bila nama SAN hidup dan milik target. Kontrol: nama acak tidak ada.
- **I-265 Diff permukaan antarwaktu:** enumerasi berkala, host baru/menghilang;
  vonis bila host baru terverifikasi scope. Kontrol: snapshot sama diulang tetap.
Hasil mentah = lead; vonis dari verifikasi kepemilikan/scope, bukan output tool.

## Metode per tool lanjutan 28 Des 2026 — subfinder, naabu, dnsx (lab I-266–I-274)

- **subfinder I-266–I-268:** subdomain menggantung, rekursi label,
  wildcard gate. Kontrol: label acak tidak resolve, wildcard terdeteksi.
- **naabu I-269–I-271:** port non-HTTP terbuka, rantai CDN-aware,
  rate policy. Kontrol: port tertutup diam, host canary dikenal.
- **dnsx I-272–I-274:** resolusi massal, dangling record, wildcard.
  Kontrol: nama mustahil NXDOMAIN, wildcard sama untuk label acak.
- Jalankan lewat `runner.py tool-rencana <tool> kunci=nilai` sesudah
  scope tertulis; hasil mentah = lead, bukan temuan.
