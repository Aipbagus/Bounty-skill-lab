# Detail Uji API — Kedudukan, OWASP API Top 10 & Alur Lima Tahap

Penggalian API berstatus kandidat: hubungan dengan referensi, kerangka OWASP API Security Top 10 2023, alur rekon pasif sampai packaging, dan tiga prinsip lintas-kelas. Rujukan § dalam berkas API: §4.1–4.5 di `references/api-otorisasi-auth.md`, §4.6–4.12 di `references/api-graphql-race-ssrf.md`, §5–10 di `references/api-tooling-bukti.md`.

---

# Uji API — Skill Khusus Pengujian Keamanan API (REST, GraphQL, WebSocket)

> **AI LOAD INSTRUCTION**: muat saat permukaan target adalah API (REST/GraphQL/WebSocket) di tahap alur kita; standar bukti tetap dari `../web-api-audit/SKILL.md` hunt-methodology — skill ini mendalami, bukan menggantikan.

Skill: API Testing — penggalian khusus pengujian API di dalam perburuan
bug bounty: rekon permukaan API, matriks otorisasi per peran, dan
pembuktian per kelas, dibangun riset-dulu dari sumber otoritatif dan
praktisi terbukti (aturan berdiri: skill baru tidak
pernah ditulis dari pengetahuan sendiri).

Catatan riset lengkap:
`~/workspace/research_notes/api-skill-20261202/` (RISET-1 sumber resmi,
RISET-2 praktisi, RISET-3 disclosed report, RISET-4 rekon & tooling).

**Status: KANDIDAT.**Semua pola di skill ini berstatus kandidat —
sama seperti modul-modul baru lain di hunt-methodology — sampai
hasil lapangan pada target nyata membuktikannya (gerbang promosi di
§10). Jangan menyajikan pola skill ini sebagai metode yang sudah
terbukti di portofolio kita.

## 0. Kedudukan terhadap hunt-methodology — mendalami, bukan menduplikasi

Skill ini adalah **penggalian**dari permukaan API yang sudah dipetakan
skill induk `hunt`, khususnya `../web-api-audit/SKILL.md`:

| Topik | Di referensi (loop dasar) | Di skill ini (penggalian) |
|---|---|---|
| BOLA/IDOR | Famili 1 — loop A/B inti | §4.1 — metodologi sistematis dari spec (BOLABuster), referensi tak langsung, pola disclosed |
| Mass assignment | Famili 2 | §4.5 — diff GET-vs-PATCH, uji nilai valid/invalid, pola field status finansial |
| JWT & token API | Famili 3 | §4.4 — cek normatif RFC 9700/OIDC (MUST vs SHOULD) di atas loop famili 3 |
| GraphQL | Famili 8 | §4.6 — urutan uji penuh, rekonstruksi skema, graph traversal, fingerprinting engine |
| Paritas versi/klien | Famili 13 | §4.8 — pemetaan versi dari inventaris API9 + diff antarversi |
| Asinkron/WebSocket | Famili 16 | §4.7 — penegasan per-pesan + CSWSH, merujuk loop famili 16 |

Yang **tidak**ditulis ulang di sini dan tetap otoritatif di tempatnya:

- **Standar bukti seragam**— hidup di `../web-api-audit/SKILL.md` ("Standar bukti
  seragam", berlaku untuk semua famili) dan dirujuk oleh §6 skill ini.
- **Disiplin fase, Gate 8, kelas kehilangan dana, packaging**— hidup
  di `hunt/../hunt-methodology/SKILL.md` (tahap alur kita). Skill ini mempertajam matriks
  uji Uji dalam untuk permukaan API; ia tidak mengganti fase apa pun.
- **Format laporan**— sebelum draf apa pun, skill
  `../report-writing/SKILL.md` tetap wajib dijalankan.

**Kapan dipakai:**target atau irisan target yang permukaannya API —
program Web2 dengan API sebagai aset, baris API di program platform
mana pun, API trading/pembayaran (preseden kebutuhan: HyperLink,
KOMOJU), backend mobile, dan permukaan GraphQL/WebSocket pendamping
target Web3.

## 1. Kerangka cakupan — OWASP API Security Top 10 2023

Checklist cakupan uji skill ini adalah daftar resmi OWASP API Security
Project edisi 2023. Setiap kategori wajib punya uji lulus/gagal yang
tertulis; kategori yang tidak diuji dicatat alasannya (di luar scope,
tidak ada permukaannya, terlarang aturan program).

| ID | Kategori resmi | Kelas di skill ini |
|---|---|---|
| API1:2023 | Broken Object Level Authorization | §4.1 |
| API2:2023 | Broken Authentication | §4.4 |
| API3:2023 | Broken Object Property Level Authorization | §4.3, §4.5 |
| API4:2023 | Unrestricted Resource Consumption | §4.9 |
| API5:2023 | Broken Function Level Authorization | §4.2 |
| API6:2023 | Unrestricted Access to Sensitive Business Flows | §4.9 |
| API7:2023 | Server Side Request Forgery | §4.11 |
| API8:2023 | Security Misconfiguration | §4.4, §4.6 (konfigurasi) |
| API9:2023 | Improper Inventory Management | §2, §4.8 |
| API10:2023 | Unsafe Consumption of APIs | §4.12 |

Dua disiplin klasifikasi dari sumber resmi yang mengikat pelaporan:

- **BOLA ≠ BFLA.**Pengguna berhak atas fungsinya tetapi tidak atas
  objeknya = BOLA (API1). Pengguna mengakses fungsi yang sama sekali
  bukan haknya = BFLA (API5). Salah klasifikasi adalah kesalahan
  laporan. [OWASP API1/API5, RISET-1 §1]
- **BOPLA adalah satu akar dua arah:**properti objek yang boleh
  *dibaca* berlebih (dulu "excessive data exposure") dan properti yang
  boleh *ditulis* berlebih (dulu "mass assignment") dilebur OWASP ke
  API3:2023. Uji keduanya sebagai satu keluarga dengan dua loop.
  [OWASP API3, RISET-1 §1; Yalon & Silva, RISET-2 §7]
- Urutan Top 10 adalah dokumen awareness berbasis konsensus pakar,
  **bukan**peringkat frekuensi statistik — jangan mengklaim urutan =
  frekuensi kejadian dalam laporan. [RISET-1 §1, catatan metodologi]

## 2. Alur kerja — lima tahap

### Tahap A — Rekon pasif (peta dulu, sentuh belakangan)

Urutan tangga pasif→aktif ini adalah urutan resmi PortSwigger dan
dikodifikasi juga oleh ZAP (baseline = spider + passive, tidak
menyerang; active scan adalah anak tangga terpisah). Setiap anak
tangga menambah konteks yang membuat langkah berikutnya jauh lebih
kecil dan tepat daripada brute-force buta. [RISET-4 §5.1]

1. **Dokumentasi dulu.**"Always start your recon by reviewing the
   documentation." Dokumentasi human-readable dan machine-readable;
   dari rekon awal tentukan: parameter wajib + opsional, HTTP methods
   dan media formats yang diterima, **rate limits**, dan **authentication
   mechanisms**— batas laju dan mekanisme auth adalah *data rekon*
   yang dikumpulkan sebelum pengujian, bukan sesuatu yang ditemukan
   dengan menabraknya. [PortSwigger API testing, RISET-1 §2, RISET-4 §5.1]
2. **"Press all the buttons."**Jalankan semua fungsi yang terlihat
   dari akun uji sendiri — ganti nama, email, negara, sandi — dan
   catat fungsi apa saja yang ada, sebelum rekon teknis berat. Lalu
   berhenti di basic recon dan fokus ke eksploitasi manual; recon
   otomatis adalah arena yang sudah didominasi hunter lain.
   [Katie Paxton-Fear, RISET-2 §6]
3. **Mining spesifikasi.**Buru spec machine-readable:
   - jalur yang terverifikasi dari docs resmi: `/api`,
     `/swagger/index.html`, `/openapi.json`, `/swagger.json`,
     `/v3/api-docs`;
   - **teknik strip base path:**dari satu endpoint yang dikenal
     (mis. `/api/swagger/v1/users/123`) naik bertingkat —
     `/api/swagger/v1`, `/api/swagger`, `/api` — induknya sering
     membalas dokumentasi interaktif atau daftar operasi;
   - daftar jalur yang lebih panjang dari komunitas boleh dipakai
     sebagai *wordlist fuzzing*, tetapi jangan pernah mengutipnya
     sebagai "jalur resmi";
   - bedakan **spec mentah vs UI**: URL yang me-render HTML adalah
     Swagger UI/ReDoc — cari lokasi definisi JSON/YAML mentahnya
     (periksa konfigurasi `url`/`urls` di sumber halaman UI). Memberi
     Burp URL UI alih-alih definisi mentah adalah kesalahan klasik.
   [PortSwigger, RISET-4 §1.2; FAQ Burp API scanning, RISET-4 §1.2]
4. **Koleksi Postman publik.**Cari organisasi target di Postman API
   Network / public workspaces: semua elemen workspace publik (collection,
   environment, mock, monitor) bersifat publik dan sering memuat
   endpoint, contoh request/response, dan nama variabel environment
   yang tidak muncul di UI web. Postman sendiri memperingatkan risiko
   exposed secrets di workspace publik dan menyediakan Secret Scanner
   — temuan rahasia di sana tetap tunduk aturan program (lihat §7).
   [Postman Docs, RISET-4 §1.4–1.5]
5. **Ekstraksi endpoint dari bundle JS.**File JS memuat referensi
   endpoint yang tidak terpicu browsing. Burp Scanner mengekstrak
   sebagian saat crawl; jalur berat = BApp **JS Link Finder**;
   LinkFinder hanya pelengkap (stale, lihat §5 tooling). Hasil regex adalah
   kandidat bising: dedup → saring pola API (`/api/`, `/vN/`,
   `/graphql`) → probe hidup/mati → buang milik CDN/library pihak
   ketiga. [PortSwigger, RISET-4 §2]
6. **Penemuan GraphQL.**Kirim universal query `query{__typename}`
   ke suffix umum (`/graphql`, `/api`, `/api/graphql`, `/graphql/api`,
   `/graphql/graphql`, varian `/v1`); respons `{"data":{"__typename":
   "Query"}}` menandakan endpoint GraphQL. Coba GET dan POST
   `application/x-www-form-urlencoded` bila POST JSON gagal.
   [PortSwigger GraphQL, RISET-1 §2, RISET-4 §3.5]
7. **Pemetaan versi & host.**Catat semua versi yang terlihat
   (`/v1`, `/v2`, `/v3`), varian host (`api.`, `staging.`, `dev.`,
   `beta.` — hanya yang di dalam scope program), dan asal klien tiap
   endpoint. Ini bahan baku §4.8. [OWASP API9, RISET-4 §3.2]
8. **Recon 3 fase (kerangka Corey Ball):***Cast a Wide Net* (info
   umum: Google dorking terarah dengan operator `intitle`/`inurl`/
   `filetype`/`site` + GHDB, Shodan, DNS, Amass, pencarian repository
   dan kebocoran di GitHub) → *Adapt and Focus* (persempit dan
   silangkan temuan antar-tool — jangan andalkan satu tool; contoh
   eksplisitnya: API key privileged yang terposting di GitHub) →
   *Document the Attack Surface* (dokumentasikan + buat task list).
   [Corey Ball, *Hacking APIs*, RISET-2 §1]

### Tahap B — Pemetaan permukaan (inventaris bertanda sumber)

Satukan semua temuan Tahap A menjadi satu inventaris endpoint, tiap
baris bertanda: **sumber**(traffic / JS / spec / Postman / introspeksi),
**versi**, **asal klien**(web / mobile / tidak diketahui), **method**,
**peran yang sah**, **objek yang disentuh**. Lalu:

- **Diff spec vs traffic:**endpoint yang hidup tetapi tidak ada di
  spec (atau sebaliknya masih di spec tetapi sudah tidak ditautkan
  UI) adalah prioritas uji API9 — di sanalah kontrol sering tertinggal.
  Spec bisa basi; traffic nyata adalah penyeimbang. [RISET-4 §1.5, §4.6]
- **Peta Producer → Consumer (BOLABuster, tahap 2–3):**endpoint yang
  mengeluarkan parameter yang dibutuhkan endpoint lain = Producer;
  yang mengonsumsi = Consumer. Bangun dependency tree per endpoint
  kandidat: tanpa peta ini uji stateful gagal sebelum mencapai target.
  [Mazon & Chen, Unit 42, RISET-2 §8]
- **Identifikasi PVE (Potentially Vulnerable Endpoints):**saring
  endpoint terautentikasi yang parameter inputnya secara unik
  mengidentifikasi objek data (username, email, teamId, invoiceId,
  visitId) dan yang mereferensikan/mengembalikan data sensitif.
  Hanya PVE yang masuk matriks uji otorisasi penuh. [BOLABuster tahap 1]
- **Nilai uji hanya dari objek yang benar-benar ada:**parameter uji
  diisi nilai yang memetakan ke objek eksisting (diambil dari respons
  Producer); fuzzing nilai acak tidak akan pernah memicu BOLA.
  [BOLABuster, RISET-2 §8]

### Tahap C — Matriks uji per peran/kelas

Untuk setiap PVE susun matriks: baris = operasi (method × endpoint),
kolom = konteks pemanggil — **anonim, akun uji A (pemilik), akun uji B
(bukan pemilik, peran sama), akun uji peran rendah, akun uji peran
lain/tenant lain**. Tiap sel diuji dan dicatat keputusannya
(diizinkan/ditolak + isi respons). Matriks ini adalah bentuk konkret
dari matriks authZ Uji dalam skill induk untuk permukaan API, diperluas
dengan dua penegasan:

- **Uji verb tulis pada endpoint yang bacanya aman.**Pola disclosed
  yang paling sering dibayar: cek kepemilikan ada di GET/UI tetapi
  hilang di DELETE/mutation/update. [RISET-3, sintesis pola 1]
- **Uji semua HTTP method pada resource yang sama**(GET/POST/PATCH/
  DELETE/OPTIONS) dan **content type alternatif**(JSON ↔ XML ↔ form)
  — perilaku dan pertahanan bisa berbeda per method dan per format,
  termasuk pertahanan injeksi. Saat menguji method, **targetkan
  low-priority objects**agar tidak mengubah item kritis atau membuat
  record berlebihan. [PortSwigger, RISET-1 §2, RISET-4 §3.3]

### Tahap D — Pembuktian

Ikuti standar bukti di §6. Prinsip penutup dari pola disclosed:
**kontrol negatif dulu, serangan kedua**(halaman yang terbukti
tertutup bagi peran minimal; kampanye yang terbukti pending; URL asing
yang terbukti ditolak) — kontrol membuat delta serangan tidak bisa
dibantah triager. [RISET-3, pola pembuktian 2]

### Tahap E — Packaging

Tunduk penuh pada skill induk Laporan + `../report-writing/SKILL.md`.
Kandidat API keluar dengan: pasangan request/respons A/B, aftermath
di permukaan otoritatif (§6), klasifikasi API1–API10 yang benar (§1),
kelas kehilangan dana, dan angka dampak terukur.

## 3. Tiga prinsip lintas-kelas (berlaku di semua §4)

1. **Handler tulis lebih lemah dari handler baca.**Cek kepemilikan
   sering ada di GET/UI tetapi hilang di DELETE/mutation/update —
   menguji verb tulis pada endpoint yang bacanya aman adalah langkah
   bernilai tertinggi di seluruh skill ini. [RISET-3, sintesis pola 1]
2. **Spec adalah peta, bukan temuan.**Spec terbuka, introspeksi
   aktif, dan daftar endpoint adalah informasi inventaris (konteks
   API9:2023). Temuan lahir hanya saat operasi di peta itu terbukti
   melanggar otorisasi, mengekspos data, atau bisa dimanipulasi.
   Setiap kandidat dari rekon wajib lulus pertanyaan: "operasi apa,
   atas objek milik siapa, dengan peran apa, dan apa buktinya?"
   [RISET-4 §5.3]
3. **Kontrol negatif dulu, serangan kedua.**Buktikan dulu keadaan
   amannya (halaman tertutup bagi peran minimal, kampanye berstatus
   pending, URL asing ditolak) — kontrol membuat delta serangan
   tidak bisa dibantah. [RISET-3, pola pembuktian 2]

## Uji API (REST/GraphQL/WebSocket, tahap alur kita)

Mendalami famili 1,2,3,8,13,16; bukti/fase/Gate 8/packaging/
`../report-writing/SKILL.md` tetap di tempatnya. **OWASP API Top 10 2023:**API1 BOLA
§4.1 · API2 Broken Auth §4.4 · API3 BOPLA §4.3+4.5 · API4 Resource
§4.9 · API5 BFLA §4.2 · API6 Business Flow §4.9 · API7 SSRF §4.11 ·
API8 Misconfiguration §4.4+4.6 · API9 Inventory alur+§4.8 · API10
Unsafe Consumption §4.12. Tiap kategori uji lulus/gagal tertulis atau
alasan tak diuji. **BOLA≠BFLA**(objek vs fungsi); **BOPLA dua arah**
(baca+tulis berlebih satu keluarga); urutan Top 10 awareness, bukan
frekuensi.

**Alur:****A Rekon pasif**— dokumentasi dulu (parameter, method,
rate limit, auth = data rekon), press all buttons akun uji lalu manual,
mining spec (`/api`, `/swagger/index.html`, `/openapi.json`,
`/swagger.json`, `/v3/api-docs`, strip base path, spec mentah≠UI),
Postman publik, endpoint bundle JS, deteksi GraphQL
`query{__typename}`, versi/host in-scope, Corey Ball wide→focus→
document. **B Pemetaan**— inventaris bertanda
sumber/versi/klien/method/peran/objek, diff spec-traffic, Producer→
Consumer, PVE, nilai objek nyata saja. **C Matriks**operasi ×
(anonim/A/B/peran rendah/tenant lain) + verb tulis, semua method/
content-type, objek prioritas rendah. **D Bukti**kontrol negatif
dulu. **E Packaging**Laporan+laporan, A/B, aftermath, klasifikasi,
kehilangan dana, dampak.

**Prinsip:**handler tulis lebih lemah dari baca (uji verb tulis =
nilai tertinggi); spec peta bukan temuan ("operasi apa, objek siapa,
peran apa, buktinya?"); kontrol negatif dulu.

**Penggalian §4:**4.1 BOLA BOLABuster/referensi tak langsung/ID sah ·
4.2 BFLA delta UI-API, peran×tenant · 4.3 BOPLA baca field-per-field,
serialisasi utuh · 4.4 RFC 9700/OIDC MUST=pelanggaran, SHOULD=
kelemahan, uji tanpa auth · 4.5 diff GET-PATCH, valid vs invalid,
field dari respons (saldo-langsung belum terbukti disclosed) · 4.6
GraphQL fingerprint/rekonstruksi Clairvoyance/per-path/batching/
demand control/injection/CSRF GET/trusted docs (APQ≠safelist bypass) ·
4.7 WebSocket per-pesan+CSWSH · 4.8 diff versi, host bayangan
in-scope saja, mobile prinsip, secret mobile · 4.9 demonstrasi
terkecil bukan banjir, API6 wajib kerugian bisnis · 4.10 race
check-then-act, kecil cukup, ledger hak=1 vs hasil=N · 4.11 SSRF
baca-balik (303 webhook, substring) + SSPP · 4.12 konsumsi pihak
ketiga, uji hanya scope program.

**Pagar:**aturan program tertinggi; fase terautentikasi akun uji
sendiri sesudah operator membuka — tanpa itu rekon+inventaris saja;
scanner pasif/safe, kecil, konkurensi rendah, cek DoS diexclude;
rahasia rekon tak dipakai di luar izin; Muse tak submit atas nama
operator. **Checklist:**aturan+fase? docs/spec/Postman/JS/GraphQL,
rate+auth; inventaris/diff/PVE/Producer-Consumer; matriks+verb/
method/content-type; §4.1–4.12; kandidat kontrol+aftermath+
klasifikasi+dana+dampak+Gate 8; jangan-lapor dicek.

**Jangan-lapor API:**introspeksi sendirian; rate-limit/header tanpa
dampak; spec terbuka; ID sekuensial tanpa gagal otorisasi; field
publik/200 kosong; header hilang generik; SHOULD sebagai MUST;
safelist APQ/trusted-docs publik; sinyal scanner unverifikasi; beda
UI tanpa beda keputusan; versi lama kontrol sama; ID diabaikan.
