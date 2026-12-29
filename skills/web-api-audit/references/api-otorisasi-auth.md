# Detail Uji API §4.1–4.5 — BOLA, BFLA, BOPLA, Auth/Token, Mass Assignment

Penggalian sistematis dari spec (BOLABuster), delta UI-vs-API, excessive data exposure, cek normatif RFC 9700/OIDC, dan diff GET-vs-PATCH.

Rujukan § API: §0–3 alur di `references/api-alur.md`, §4.1–4.5 di `references/api-otorisasi-auth.md`, §4.6–4.12 di `references/api-graphql-race-ssrf.md`, §5–10 di `references/api-tooling-bukti.md`; famili referensi di detail famili.

---

## 4. Penggalian per kelas

### 4.1 BOLA sistematis (API1:2023)

Loop dasar: referensi famili 1. Penggalian skill ini adalah *sistematika*
dari spec, bukan dari browsing saja — metodologi **BOLABuster**
(Mazon & Chen, Unit 42 Palo Alto Networks; DEF CON 32 AppSec Village;
hasil terdokumentasi: CVE-2024-1313 Grafana, CVE-2024-22278 Harbor,
15 CVE Easy!Appointments) [RISET-2 §8]:

1. **PVE dari spec** (Tahap B di §2): hanya endpoint terautentikasi
   berparameter pengidentifikasi objek.
2. **Dependency tree per PVE** (Producer→Consumer); tiap path
   daun-ke-root menjadi satu execution path dan satu test plan.
3. **Test script dua-user:** user A membuat objek, user B mencoba
   membaca/mengubah/menghapus objek A; sukses B = indikasi BOLA,
   403 = aman. Script mengotomatiskan registrasi, login, token
   refresh. **Urutan aman:** jalankan test yang menghapus/mengubah
   objek paling akhir agar tidak merusak objek yang dibutuhkan test
   lain; pastikan semua call dalam path berhasil *kecuali* call ke
   PVE — hasil call PVE itulah vonisnya; positif tetap diverifikasi
   manusia untuk menilai dampak.
4. **Kenapa fuzzer biasa melewatkannya:** eksploitasi BOLA yang sukses
   tampak sebagai request normal berstatus 200 tanpa payload
   mencurigakan dan tanpa error — deteksi harus berbasis *perbandingan
   perilaku antar-user*, bukan signature payload.

Pola permukaan dari disclosed report yang dibayar [RISET-3 §A]:

- **Referensi tak langsung adalah BOLA juga.** ID korban tidak harus
  di URL: foreign-key yang disisipkan ke arsip import membuat objek
  privat proyek lain muncul di proyek penyerang (GitLab project
  import, $20.000 Critical). Uji permukaan import/export, bulk, dan
  struktur bersarang dengan FK objek akun uji B.
- **ID dipanen dari sumber sah, bukan brute-force buta:** share link
  publik (Snapchat Spotlight delete, $15.000), daftar member, traffic
  aplikasi sendiri (MTN riwayat recharge via mobile API). Enumerasi
  tanpa kegagalan otorisasi bukan IDOR — ID sekuensial *memperluas*,
  bukan *menciptakan*, lubang (konsisten dengan pelajaran bugbounty.wiki).
- **Kontrol OWASP yang tidak cukup:** membandingkan user ID sesi
  (mis. dari JWT) dengan parameter ID **bukan** solusi BOLA yang
  memadai — hanya menutup sebagian kecil kasus. Jangan menerima
  "sudah ada cek ID" sebagai bukti aman; uji objeknya. [RISET-1 §1]
- **Uji BOLA sampai dampak nyata bila pola memungkinkan** — preseden
  riset Alissa Knight (Scorched Earth, 55 aplikasi finansial): BOLA
  pada API perbankan dibuktikan sampai mengubah PIN dan memindahkan
  dana antar akun uji; 100% API yang diujinya rentan BOLA. Dalam
  konteks bounty kita, "dampak nyata" selalu atas objek akun uji
  sendiri (§6, §7). [RISET-2 §5]

### 4.2 BFLA — fungsi bukan haknya (API5:2023)

Tiga pertanyaan resmi OWASP sebagai loop inti [RISET-1 §1]:

1. Bisakah regular user mengakses administrative endpoints?
2. Bisakah pengguna melakukan aksi sensitif (create/modify/delete)
   yang bukan haknya hanya dengan mengganti HTTP method
   (mis. `GET` → `DELETE`)?
3. Bisakah user grup X mengakses fungsi grup Y hanya dengan menebak
   URL endpoint dan parameter (mis. `/api/v1/users/export_all`)?

Pola disclosed [RISET-3 §B]:

- **Delta UI-vs-API adalah seluruh tekniknya:** buat user peran
  paling terbatas, buktikan halaman/fungsi tertutup dari UI (kontrol
  negatif), lalu panggil endpoint API-nya langsung dengan sesi yang
  sama. Preseden: Elastic App Search — peran minimal memanggil
  `GET /api/as/v1/credentials/` dan menerima daftar API key termasuk
  key berkekuatan admin.
- **Silang peran × silang tenant:** kombinasikan "peran tidak boleh
  menulis" dengan "objek bukan milik tenant-nya" dalam satu request —
  preseden Helium: user read-only menghapus undangan organisasi lain
  dengan identifier yang dipanen dari konteks admin organisasi sendiri.
- Fungsi admin yang tersembunyi di dalam regular controller tetap
  wajib cek group/role (kontrol yang diharapkan OWASP: deny by
  default, explicit grant per role, administrative controller
  mewarisi cek otorisasi). Fungsi yang hanya "tidak ditautkan UI"
  bukan kontrol.

### 4.3 BOPLA baca — excessive data exposure (API3:2023, arah baca)

- **Baca respons field-per-field** pada setiap representasi objek:
  API rentan bila properti sensitif yang tidak boleh dibaca pengguna
  ikut terekspos. Preseden resmi OWASP: respons GraphQL `reportUser`
  membocorkan `fullName` dan `recentLocation` pengguna yang dilaporkan.
  [RISET-1 §1]
- **Endpoint analysis ala Corey Ball:** gunakan API sebagaimana
  mestinya, impor request ke Postman, baca response mencari data
  berlebih yang tidak ditampilkan UI. [RISET-2 §1; juga modul Endpoint
  Analysis APIsec University, RISET-2 §2]
- **Serialisasi objek utuh adalah permukaan tersendiri:** preseden
  GitLab ($12.000) — perintah yang menamai proyek asing mengembalikan
  model proyek terserialisasi utuh termasuk Runner token-nya, padahal
  proyek itu tidak dapat diakses. Bukti intinya ada di *isi respons*,
  bukan di pergantian ID URL. [RISET-3 R3-16]
- **Properti berlebih tanpa penukaran ID:** preseden HackerOne
  ($12.500) — email privat akun yang diundang sudah ada di payload
  operasi kolaborator GraphQL sebelum undangan diterima. Tidak ada ID
  yang ditukar; propertinya sendiri yang berlebih. [RISET-3 R3-17]
- Kontrol yang diharapkan: cherry-pick properti yang dikembalikan
  (hindari `to_json()`/`to_string()` generik), schema-based response
  validation, struktur data seminimal kebutuhan endpoint. [RISET-1 §1]

### 4.4 Broken authentication & token (API2:2023 + RFC 9700 + OIDC)

Loop token/JWT dasar: referensi famili 3; loop OAuth/OIDC dasar: referensi
famili 4. Penggalian skill ini = **cek normatif** dari RFC 9700
(OAuth 2.0 Security BCP, BCP 240, Jan 2025) dan OIDC Core §16 —
dengan disiplin level kewajiban: deviasi atas **MUST/MUST NOT**
adalah pelanggaran; deviasi atas **SHOULD/RECOMMENDED** adalah
kelemahan praktik — laporkan dengan level yang benar, jangan
menyamakan keduanya. [RISET-1 §3]

Cek MUST/MUST NOT (kandidat temuan bila terbukti berdampak):

- **Exact string matching redirect URI** — satu-satunya pengecualian
  sah: nomor port pada `localhost` redirect URI native apps. Pattern
  matching (wildcard subdomain, awalan longgar) adalah sumber
  serangan terdokumentasi.
- **Open redirector dilarang** pada client/AS — ia mengeksfiltrasi
  authorization code dan access token.
- **PKCE:** public clients MUST memakai PKCE; metode yang sah `S256`
  (`plain` = deviasi); AS MUST menegakkan `code_verifier` bila
  `code_challenge` dikirim; token request berisi `code_verifier`
  tanpa `code_challenge` di authorization request = celah downgrade.
- **ROPC/password grant MUST NOT** digunakan.
- **Refresh token public client** MUST sender-constrained atau
  memakai rotation — uji replay: token lama yang masih bisa dipakai
  ulang setelah rotasi = temuan.
- **Anti-mix-up REQUIRED** bila client berinteraksi dengan >1 AS:
  validasi parameter `iss` (RFC 9207) atau `iss` ID Token.
- Authorization response MUST NOT lewat koneksi tak terenkripsi;
  redirect URI `http` dilarang kecuali loopback native clients.

Cek SHOULD (kelemahan — nilai bersama dampaknya):

- Sender-constraining access token (mTLS RFC 8705 / DPoP RFC 9449):
  replay token tanpa proof kepemilikan pengikatnya.
- Audience restriction: token untuk API A dipakai di API B; RS wajib
  menolak token yang bukan untuknya.
- Client authentication asimetris (`private_key_jwt`/mTLS) diutamakan
  atas client secret simetris yang lemah.
- Metadata AS (RFC 8414) diterbitkan dan dipakai client.

Cek API2 dari OWASP (melengkapi famili 3) [RISET-1 §1]:

- Credential stuffing/brute force pada login **dan** pada endpoint
  recovery/reset — recovery diperlakukan setara login untuk rate
  limiting dan lockout; anti-brute-force autentikasi harus lebih
  ketat dari rate limit API reguler.
- Token unsigned/weakly signed (`alg:none`), tanda tangan dimodifikasi,
  token kedaluwarsa tetap diterima; kredensial/token dikirim di URL.
- Operasi sensitif (ubah email/sandi) tanpa re-authentication —
  skenario resmi: ganti email hanya dengan bearer token, lalu reset
  password untuk mengambil alih akun.
- **Uji tanpa autentikasi sama sekali** (preseden Alissa Knight):
  matikan cookies/token dan lihat apakah API tetap melayani —
  pada riset 300 bank, transfer dan ganti PIN bisa dilakukan tanpa
  OAuth2 token. [RISET-2 §5]
- Varian hunter: uji IDOR pertama lewat penghapusan cookies — request
  yang tetap berhasil tanpa sesi membuktikan broken auth.
  [Katie Paxton-Fear, RISET-2 §6]

**Bukan temuan (dari sumbernya):** perbedaan port `localhost` native;
redirect `http` loopback native; CORS pada token/metadata/jwks/
registration endpoints untuk browser-based clients. [RISET-1 §3]

### 4.5 Mass assignment (API3:2023, arah tulis)

Loop dasar: referensi famili 2. Penggalian:

- **Diff GET-vs-PATCH (PortSwigger):** bandingkan objek yang
  dikembalikan `GET` dengan field yang diterima `PATCH`/`POST`.
  Field ekstra pada objek GET (preseden resmi: `id`, `isAdmin` di
  `GET /api/users/123` yang tidak ada di PATCH) adalah kandidat
  parameter tersembunyi yang ter-bind otomatis. [RISET-1 §2, RISET-4 §2.2]
- **Uji nilai valid vs invalid:** tambahkan properti sekali dengan
  nilai valid (`"isAdmin": false`) dan sekali invalid
  (`"isAdmin": "foo"`). Perilaku yang berbeda menandakan nilai
  benar-benar masuk logika; lalu kirim nilai target dan verifikasi
  akses yang diperoleh dengan menelusuri aplikasi sebagai pengguna
  itu. [PortSwigger, RISET-1 §2]
- **Nama field dipanen dari respons, bukan ditebak buta** — pola dua
  disclosed yang dibayar: daftar member membocorkan field peran pada
  objek sendiri (fabric.io, member → admin tim, $1.400); request
  update iklan memuat field status persetujuan di dalamnya (Reddit
  Ads — menulis `admin_approval`/`effective_status` membuat iklan
  aktif melewati review + pembayaran, $5.000 High). [RISET-3 §C]
- **Kejujuran cakupan:** mass assignment yang *langsung* menulis field
  saldo/balance tidak ditemukan contoh terverifikasinya dalam
  tambangan disclosed putaran ini — yang terbukti berhenti di
  peran/status. Jangan mengklaim pola saldo-langsung sebagai pola
  terbukti; bila ditemukan di lapangan, ia temuan baru, bukan pola.
  [RISET-3, celah bukti]
- Skenario resmi OWASP untuk arah tulis: menambahkan
  `"total_stay_price"` pada approve booking; `"blocked": false` pada
  update video untuk membuka konten yang diblokir. Bila properti
  tidak muncul di respons, lakukan *side-effect analysis*. [RISET-1 §1]
- WSTG: skenario *API Mass Assignment* ada sebagai WSTG-APIT-07 di
  branch latest/draft WSTG — kutip v4.2 (§4.12 = GraphQL saja) untuk
  sitasi formal; jangan mengklaim WSTG v4.2 punya checklist REST.
  [RISET-4 §3.1, §6]
