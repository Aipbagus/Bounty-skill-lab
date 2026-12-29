# Detail Uji API §4.6–4.12 — GraphQL, WebSocket, Paritas, Race, SSRF

GraphQL dalam, koneksi persisten/CSWSH, paritas versi/klien, resource/business-flow, race finansial, SSRF baca-balik + SSPP, dan unsafe consumption.

Rujukan § API: §0–3 alur di `references/api-alur.md`, §4.1–4.5 di `references/api-otorisasi-auth.md`, §4.6–4.12 di `references/api-graphql-race-ssrf.md`, §5–10 di `references/api-tooling-bukti.md`; famili referensi di detail famili.

---

### 4.6 GraphQL dalam

Loop dasar: referensi famili 8. Penggalian dari dua buku/sumber
terverifikasi — *Black Hat GraphQL* (Aleks & Farhi, No Starch 2023)
dan riset Escape (Kalos & Carossio; 130.000+ endpoint di *State of
GraphQL Security 2023*; ±200.000 GraphQL API dari scan 1 juta domain,
BSidesSF 2025) [RISET-2 §3–4]:

**Urutan uji (struktur Black Hat GraphQL):** attack surface →
reconnaissance → denial of service → information disclosure →
authentication & authorization bypasses → injection → request
forgery & hijacking → disclosed vulnerabilities. Data collection dan
target mapping mendahului query apa pun.

1. **Fingerprinting engine:** graphw00f (Farhi) mengirim campuran
   benign + malformed queries; mode `-d` (detect — cari endpoint)
   lalu `-f` (fingerprint — tentukan engine); petakan hasil ke
   **GraphQL Threat Matrix** untuk tahu pertahanan bawaan tiap
   teknologi dan apakah aktif secara default.
2. **Introspeksi mati ≠ skema aman — rekonstruksi via suggestions:**
   error suggestion (`Did you mean 'productInformation'?`) membocorkan
   potongan skema; **Clairvoyance** mengotomatisasi pemulihan skema
   dari field suggestions + wordlist (wordlist terbaik =
   target-specific: nama valid dari traffic/JS/mobile target).
   Preseden Escape: alur ini sampai menemukan unprotected password
   reset mutation → pengambilalihan akun admin. Bypass lain:
   pertahanan introspeksi berbasis regex bisa dilewati karakter yang
   diabaikan GraphQL tetapi tidak oleh regex (spasi/newline/koma
   setelah `__schema`); coba juga method alternatif — introspeksi
   mungkin hanya dimatikan untuk POST. [RISET-1 §2, RISET-4 §4.5]
3. **Deep Graph Security Testing (metodologi khas Escape):**
   tinggalkan urutan request linear ala DAST lama — (1) identifikasi
   sensitive fields/objects di skema, (2) telusuri **semua path**
   menuju semua field dan uji **semua resolver**, termasuk yang
   deeply nested, untuk data leak, access control flaw, dan
   injection. Satu entitas bisa dicapai lewat banyak path; mutation
   admin yang "tersembunyi" bisa dicapai lewat path lain — otorisasi
   diuji per-path, bukan per-endpoint. Preseden nyata mereka: tabel
   login-history yang tergenerate otomatis dari skema DB terekspos
   sebagai query yang berisi hashed password user.
4. **Otorisasi per resolver/operasi** — pola disclosed yang dibayar:
   mutation sertifikasi HackerOne menghapus record pengguna lain
   ($12.500); query + mutation billing Shopify membaca invoice dan
   mengunduh PDF toko lain ($5.000). A/B dua akun per operasi,
   persis pola REST, diterapkan per resolver. [RISET-3 §D]
5. **Batching & aliasing:** satu HTTP request membawa banyak operasi
   — rate limiter berbasis jumlah request gagal total. Tiga bentuk:
   array of operations, alias atas field yang sama (preseden
   PortSwigger: banyak alias `isValidDiscount` mengecek banyak kode
   diskon dalam satu request), dan named-operation batching
   (preseden dibayar: HackerOne — ribuan report tercipta melewati
   batas per-request, tetapi hanya **Low/$500**: batching tanpa
   rantai ke data/fungsi sensitif dibayar murah; rantai ke brute
   force login/OTP adalah bentuk bernilainya — skenario resmi OWASP
   API2 memakai batching mutation `login` untuk melewati rate limit
   login). [RISET-1 §1–2, RISET-2 §3, RISET-3 R3-11]
6. **Demand control berlapis (yang dinilai, dari graphql.org):**
   depth limiting (tolak sebelum eksekusi) + batas list-nesting
   terpisah yang lebih kecil + breadth/batch limiting (top-level
   fields, aliases, jumlah operasi) + pagination wajib pada list
   fields + query complexity analysis (bobot per field, maximum
   cost). Rate limit yang hanya menghitung request di network layer
   umumnya tidak cukup untuk GraphQL. Nilai **paket kontrolnya**,
   bukan satu angka: depth limit yang "tinggi" saja bukan bukti
   tidak aman bila complexity analysis + rate limiting di business
   layer bekerja. [RISET-1 §4]
7. **Injection di resolver:** GraphQL bukan tameng — riset Escape
   menemukan SQL, NoSQL, bahkan Bash command injection di dalam
   layanan GraphQL. Uji argumen resolver seperti argumen REST;
   *Black Hat GraphQL* menuntut injection diuji di tiga lapisan:
   server, database, dan client browser. [RISET-2 §3–4]
8. **Konfigurasi & transport:** mutation via GET + autentikasi cookie
   = CSRF kritis (GET harus safe/idempotent); periksa penegakan
   `Content-Type: application/json` (tolak form-encoded/multipart
   untuk mutation), stack trace/error yang membocorkan path source
   dan library (lalu cocokkan ke kerentanan library dikenal), dan
   error yang membocorkan API key/secret internal. Pada 1.000
   endpoint yang diaudit Escape, ±95% punya misconfiguration level
   HTTP/potensi CSRF. [RISET-2 §3]
9. **Trusted documents / persisted queries:** untuk API first-party,
   kontrol terkuat adalah allowlist operasi (trusted documents /
   PQL safelisting Apollo). Uji: kirim operasi arbitrer bukan-ID —
   bila dieksekusi, allowlist tidak ditegakkan. **Bedakan APQ vs
   PQL:** APQ saja menerima operasi baru lewat fallback full-string
   *menurut desainnya* — mengklaim "safelist bypass" pada endpoint
   APQ-only adalah false positive. Klaim safelist hanya berlaku bila
   PQL/safelisting benar-benar dikonfigurasi. Trusted documents
   tidak dapat dipakai untuk public APIs — ketiadaannya di API
   publik bukan deviasi. [RISET-1 §4]

**Jangan-lapor GraphQL (bukti langsung):** introspeksi aktif
sendirian ditutup **Informative/None tanpa bounty** di Shopify —
program menyatakannya intended by design. graphql.org sendiri
menyebut menonaktifkan introspeksi hanya "security through obscurity"
dan tidak cukup sebagai perlindungan; PortSwigger membedakan API
publik yang sah membiarkan introspeksi aktif. Introspeksi adalah
**alat recon** untuk menemukan resolver rentan — laporannya adalah
resolver yang lolos, bukan introspeksinya. [RISET-3 JL-1; RISET-1 §2, §4]

### 4.7 WebSocket & koneksi persisten / asinkron

Loop penuh: referensi famili 16 (tiga keputusan dipisah — autentikasi
koneksi, otorisasi per-kanal/per-event, nasib pekerjaan setelah
pencabutan). Penegasan dari sisi API:

- Otorisasi yang hanya diperiksa saat handshake dan tidak pernah
  per pesan adalah pola gagalnya; uji langganan sesi A ke kanal
  objek/tenant B, kirim event/aksi tulis lewat koneksi yang dibuka
  dengan konteks peran rendah, dan uji reconnect dengan token
  kedaluwarsa/sudah dicabut. [referensi famili 16]
- **Cross-Site WebSocket Hijacking (CSWSH)** adalah bagian dari
  keluarga request forgery di *Black Hat GraphQL* Ch. 9 dan berlaku
  umum untuk WebSocket ber-autentikasi cookie tanpa validasi Origin:
  koneksi dibuka dari konteks browser korban dengan kredensial
  korban. [RISET-2 §4]
- Hasil job/ekspor asinkron yang bisa diunduh siapa pun pemegang
  tautannya tanpa batas waktu adalah BOLA orde-dua — uji dengan
  sesi B dan sesi anonim. [referensi famili 1, 16]

### 4.8 Paritas versi & klien (API9:2023)

Loop dasar: referensi famili 13. Penggalian dari inventaris §2 Tahap A:

- **Diff antarversi:** turunkan/naikkan nomor versi pada path yang
  sama dan bandingkan respons (status, skema field, keberadaan
  header auth/rate-limit). Endpoint yang hilang dari v2 tetapi hidup
  di v1 adalah prioritas uji — kontrol lama. Landasan: OWASP API9
  (versi deprecated + debug endpoints yang terekspos) dan mitigasi
  PortSwigger "protective measures on **all versions** of your API,
  not just the current production version" — penguji memeriksa semua
  versi. [RISET-4 §3.2]
- **Host bayangan:** subdomain/varian host (staging, dev, beta,
  api-old) dengan kontrol lebih lemah adalah permukaan API9 —
  **hanya bila masuk scope program**; host di luar scope tetap di
  luar scope sampai program menyatakannya termasuk. [RISET-4 §5.2]
- **Mobile vs web (dilabeli jujur sebagai penerapan prinsip, bukan
  prosedur resmi):** tidak ada dokumen resmi PortSwigger/WSTG yang
  memberi prosedur khusus mobile-vs-web. Yang terverifikasi adalah
  prinsipnya: aplikasi pemakai API adalah sumber kebenaran (dokumentasi
  bisa tidak lengkap/basi), dan inventaris API9 mencakup host + versi
  yang terdeploy. Klien mobile adalah "application that uses the API"
  yang lain: traffic-nya (dari perangkat/emulator milik penguji
  sendiri, fase aktif §7) sering memanggil versi path, header versi
  aplikasi, dan endpoint yang tidak dipakai web. Satukan endpoint
  dari web, mobile, spec, dan traffic ke satu inventaris bertanda
  asal-klien sebelum diuji. [RISET-4 §3.4]
- **Hardcoded secrets di klien mobile (rekon statis):** preseden
  Alissa Knight — static analysis APK dengan MobSF membongkar
  hardcoded API keys/tokens (54 dari 55 aplikasi pada risetnya),
  sensitive API URLs, nonstandard port, bahkan development/QA server
  yang masih bisa dijangkau; 97% aplikasi tanpa binary protection.
  Penanganan rahasia yang ditemukan tunduk §7 (pagar program +
  jangan-lapor §9 bila tidak bisa dibuktikan berdampak).
  [RISET-2 §5]

### 4.9 Resource consumption & business flow abuse (API4 + API6:2023)

- API4: request API mengonsumsi bandwidth/CPU/memory/storage dan
  sumber daya berbayar per-request (email/SMS/phone call, validasi
  biometrik). Tidak adanya batas → DoS atau kenaikan biaya
  operasional target. [RISET-1 §1]
- API6: business flow yang *sah* (beli tiket, posting komentar,
  signup, redeem) yang dapat merugikan bisnis bila dipakai
  berlebihan secara otomatis. API6 **tidak mensyaratkan bug
  implementasi** — jangan menolak kandidat API6 hanya karena "tidak
  ada bug kode"; dan jangan melaporkan otomasi biasa sebagai API6
  tanpa menunjukkan kerugian bisnisnya. [RISET-1 §1]
- **Pagar keras skill ini:** pengujian kelas ini berhenti di
  *demonstrasi batas yang terlampaui pada skala terkecil yang
  membuktikan* (satu flow, jumlah minimal, objek sendiri) — bukan
  pembanjiran. Rate limit yang dikumpulkan di Tahap A adalah batas
  yang dihormati selama pengujian kelas lain. Uji beban/volume di
  luar itu hanya bila aturan program secara eksplisit mengizinkan
  (kebanyakan melarang DoS — lihat §7, §9).
- **Jangan-lapor (bukti langsung):** klaim race/rate-limit tanpa
  aftermath terukur dinilai low-confidence dan tidak dibayar —
  preseden report yang hanya berbukti "tidak ada header rate-limit"
  tanpa race yang diperlihatkan dan tanpa batas yang terlampaui.
  Bandingkan §4.10: semua race yang dibayar menutup dengan bukti
  saldo/ledger/batas yang terlampaui. [RISET-3 JL-2]

### 4.10 Race condition pada API finansial/trading

Loop dasar: referensi famili 9. Pola disclosed yang berulang dan dibayar
[RISET-3 §E] — satu-satunya gerbang finansial yang runtuh oleh
konkurensi adalah **check-then-act non-atomik**:

- Satu entitlement sah (satu kode promo berbatas, satu hak retest,
  satu receipt IAP, satu gift card) + N request konkuren → semua
  lolos sebelum penanda "sudah dipakai" tercatat.
- **Jumlah kecil cukup:** dua pembayaran konkuren sudah membuktikan
  di Stripe (kode promosi dipakai melewati batas redemption yang
  dikonfigurasi merchant). Tidak perlu flood — dan flood melanggar
  §4.9/§7.
- **Bukti penutupnya selalu ledger:** riwayat pembayaran menunjukkan
  entri duplikat (HackerOne retest payout ganda), saldo koin
  berlipat dari satu receipt (Reddit `verify_purchase` — 9 dari 10
  request konkuren mengkreditkan), saldo akun naik beberapa kali
  lipat nilai kartu (Reverb gift card). Yang meyakinkan triager
  adalah perbandingan "hak = 1" versus "hasil tercatat = N" di
  permukaan otoritatif — bukan status respons.
- Permukaan prioritas di API trading/pembayaran: redeem/klaim,
  verifikasi receipt/pembayaran, konfirmasi payout, penarikan,
  penempatan order berbatas, dan transisi status berbayar apa pun
  yang check-then-act.

### 4.11 SSRF lewat parameter API (API7:2023) + SSPP

Loop dasar SSRF: referensi famili 12. Pola disclosed yang dibayar
[RISET-3 §G] — SSRF yang dibayar selalu punya **jalur baca-balik**
atau **jalur pintas validasi**:

- **Webhook + redirect yang tidak divalidasi ulang:** preseden Omise
  (payment gateway) — redirect biasa tampak tidak diikuti, tetapi
  redirect **303** dari server terkendali menuju endpoint metadata
  cloud diteruskan, dan isi respons metadata muncul di *delivery
  history* webhook. Dua bahan kemenangannya: status redirect
  tertentu lolos dari validasi tujuan awal, dan body respons kembali
  terbaca penyerang.
- **Validasi domain substring:** preseden DuckDuckGo — pemeriksa
  hanya mencari string domain yang diizinkan *di mana saja* dalam
  URL; meletakkan string itu di query sementara host diarahkan ke
  loopback membuka probing port internal dan pengambilan respons
  layanan internal.
- Parameter URL-fetch tanpa baca-balik dan tanpa pintas validasi
  cenderung berhenti sebagai blind SSRF bernilai rendah — buktikan
  baca-balik (respons terbaca di permukaan milik penyerang: delivery
  history, preview, hasil fetch yang disimpan) atau jangan naikkan
  kelasnya.
- **Kelas tetangga — Server-Side Parameter Pollution (PortSwigger):**
  input yang ditanam ke server-side request menuju internal API
  tanpa encoding dapat meng-override parameter internal. Teknik:
  truncating `%23`, injecting `%26` (parameter tak dikenal dulu,
  lalu parameter valid yang ditemukan), overriding parameter
  bernama sama (hasil bergantung back end: PHP parameter terakhir
  menang; ASP.NET digabung; Node/Express parameter pertama menang),
  path traversal di REST path (`%2f..%2f`), dan injeksi struktur di
  JSON/XML (input `name` yang memuat `","access_level":"administrator`
  menjadi field baru di server-side JSON). Respons yang tidak berubah
  setelah injeksi parameter invalid **belum membuktikan apa pun** —
  bisa berarti parameter disuntikkan tetapi diabaikan; wajib uji
  lanjutan. Sinyal scanner ("suspicious input transformation")
  bukan kerentanan tanpa verifikasi manual. [RISET-1 §2]

### 4.12 Unsafe consumption & pivot pihak ketiga (API10:2023)

- API target yang mengonsumsi API pihak ketiga cenderung memercayai
  data pihak ketiga melebihi user input dan memakai standar keamanan
  lebih lemah — jalur kompromi sering lewat layanan terintegrasi,
  bukan API target langsung. Uji validasi target atas respons pihak
  ketiga (field tak terduga, tipe menyimpang, otorisasi yang
  diasumsikan dari upstream). [RISET-1 §1]
- **Supply-chain pivot (preseden Alissa Knight):** bila satu
  vendor/outsourcer memakai ulang kode rentan yang sama untuk banyak
  klien, satu temuan BOLA/Broken Auth bisa diskalakan ke seluruh
  basis klien vendor itu (kasusnya: kode satu bank dipakai ulang di
  300 institusi). Dalam konteks bounty: temuan pada permukaan bersama
  (SDK, widget, shared backend) dinyatakan cakupan sebenarnya di
  laporan — tetapi pengujian tetap hanya pada program yang memberi
  scope; basis klien lain bukan izin uji. [RISET-2 §5]
