# Detail Uji API §5–10 — Tooling, Bukti, Pagar, Checklist, Jangan-Lapor, Sumber

Status tooling terverifikasi, penegasan bukti khas API, gerbang/pagar, checklist lapangan, daftar jangan-lapor, sumber, yang ditolak saat riset, dan gerbang promosi status kandidat.

Rujukan § API: §0–3 alur di `references/api-alur.md`, §4.1–4.5 di `references/api-otorisasi-auth.md`, §4.6–4.12 di `references/api-graphql-race-ssrf.md`, §5–10 di `references/api-tooling-bukti.md`; famili referensi di detail famili.

---

## 5. Tooling — status terverifikasi

Status dari repo/docs resmi masing-masing (RISET-4 §4, §6). Tool
tidak pernah menggantikan urutan §2: pasif dulu, manual terarah,
otomasi terakhir dan terbatas.

| Tool | Status | Kegunaan persis di alur |
|---|---|---|
| **Burp Suite**(PortSwigger) | Aktif penuh; docs API scanning diperbarui 27 Nov 2026 | Proxy/site map, Scanner crawl + ekstrak endpoint JS, Intruder (fuzz jalur docs, hidden endpoint, hidden parameter, HTTP verbs), Repeater, BApp: JS Link Finder, Param Miner (≤65.536 tebakan parameter), OpenAPI Parser, Content Type Converter. API-only scan dari definisi: OpenAPI 3.0/3.1 (3.2 provisional), Swagger 2.0, Postman Collection **v2.1.0 saja**, WSDL, GraphQL. Batasan: tidak me-resolve external `$ref`; YAML > 3 MB ditolak. Beri Burp URL **definisi mentah**, bukan halaman UI. |
| **ZAP**(zaproxy.org; di luar naungan OWASP sejak 2023) | Aktif | `zap-baseline.py` = spider + passive saja (sentuhan pertama). `zap-api-scan.py` impor OpenAPI/SOAP/GraphQL lalu active scan ter-tune API; `-S` safe mode menurunkannya ke baseline; `-U` user untuk scan terautentikasi dari context file. |
| **Postman**| Aktif | Mining Public Workspaces/API Network; impor spec OpenAPI (2.0–3.2) menjadi Collection; environment per peran (anon/user/admin) untuk uji otorisasi berulang. Ekspor untuk Burp harus Collection v2.1.0. |
| **Kiterunner**(Assetnote) | **Bersyarat — kode stale, data hidup.**Rilis terakhir v1.0.2 (11 Apr 2021); dataset `.kite` kontekstual (method/header/param/nilai contoh dari korpus Swagger) unik dan wordlist Assetnote masih diperbarui. Uji di lab dulu; mulai dari `routes-small`, turunkan konkurensi. Direkomendasikan juga oleh Corey Ball (*Hacking APIs*) dan Katie Paxton-Fear. | Content discovery kontekstual API — mengirim request berbentuk API yang benar, bukan tebakan path buta. |
| **InQL**(Doyensec) | Aktif (v6.1.2, Feb 2026) | Ekstensi Burp + CLI GraphQL: dump skema dari introspeksi, template query semua tipe, batch queries, engine fingerprinting, deteksi points of interest; bisa brute-force skema saat introspeksi mati. |
| **Clairvoyance**(nikitastupin) | Terawat ringan (push 5 Des 2025) | Rekonstruksi skema GraphQL saat introspeksi dimatikan, dari field suggestions + wordlist. |
| **graphql-cop**(hanya repo asli `dolevf/graphql-cop`) | Aktif (v1.16, Nov 2025) | Auditor GraphQL sekali jalan, 12 cek (introspeksi, saran field, alias overloading, batch, duplikasi field/directive, GET mutation, tracing). **Beberapa ceknya berlabel DoS — wajib `-e` exclude di konteks bounty (§7).**|
| **graphw00f**(Dolev Farhi) | Tool pendamping *Black Hat GraphQL* | Fingerprinting engine GraphQL (`-d` detect, `-f` fingerprint) → GraphQL Threat Matrix. |
| **LinkFinder**(Gerben Javado) | Stale (>2 tahun tanpa push, 0 rilis sejak 2017) | Pelengkap ekstraksi endpoint JS saja — bukan andalan tunggal; bundler modern tidak dicakup perkembangannya. |

**Ditolak:**JSFinder (tak terawat sejak 24 Nov 2021, tumpang tindih
penuh); fork `anton-kulyk/graphql-cop` (mirror 0-star buatan Okt 2026
— risiko rantai pasok; selalu repo asli dolevf); setelan bawaan
scanner agresif apa pun di target produksi program (bukan tool-nya
yang ditolak — setelan bawaannya). [RISET-4 §6]

## 6. Standar bukti — dirujuk, tidak ditulis ulang

Standar yang mengikat adalah **"Standar bukti seragam" di
`~/workspace/custom-skills/hunt/../web-api-audit/SKILL.md`**(impacts-in-scope dicek sebelum kandidat
dinilai; hanya akun sendiri + data canary; disiplin manual bila
program melarang otomasi; Gate 8; bukti aftermath untuk temuan
berbasis mutasi; tiga keluaran wajib per kandidat: tingkat validasi,
kelas kehilangan dana, angka dampak terukur). Skill ini tidak
menyalinnya — bacalah di sana. Penegasan khas API yang melengkapinya,
semuanya dari pola disclosed yang dibayar [RISET-3, pola pembuktian]:

1. **HTTP 200 sendirian tidak pernah menjadi bukti.**Bukti adalah
   aftermath yang terverifikasi di **permukaan otoritatif**: saldo
   akhir, riwayat/ledger pembayaran, daftar member setelah refresh,
   iklan yang benar-benar aktif + notifikasi persetujuannya, record
   korban yang benar-benar terhapus (diverifikasi dari sesi korban).
2. **Pasangan A/B berdampingan:**request A (objek sendiri, sah) dan
   request B (objek akun uji B) dengan respons keduanya, plus
   verifikasi akibat dari sesi B.
3. **Kontrol negatif didahulukan**dan disimpan sebagai bagian bukti
   (§2 Tahap D).
4. **Identifier dipanen dari sumber sah**(share link, daftar member,
   traffic aplikasi sendiri, respons GET objek sendiri) — bukan
   enumerasi massal atas record orang lain. Ini sekaligus menjaga
   pengujian tetap dalam batas dua akun terkendali.

## 7. Gerbang & pagar (mengikat, mengalahkan semua teknik di atas)

- **Aturan program adalah otoritas tertinggi.**Scope, larangan
  otomasi, batas rate, dan rules of engagement program yang sedang
  dikerjakan mengalahkan setiap teknik di skill ini. Rekon tidak
  memberi izin: host/versi/klien yang ditemukan dari JS atau spec
  tetapi di luar scope tetap di luar scope.
- **Fase terautentikasi hanya akun uji milik sendiri, dan hanya
  setelah operator membuka fase itu untuk target tersebut**— pagar
  berdiri lintas semua pekerjaan bounty kita. Tanpa pembukaan itu,
  pekerjaan berhenti di Tahap A–B (rekon pasif + inventaris) dan
  matriks disiapkan sebagai rencana, bukan dieksekusi.
- **Hanya akun sendiri + data canary/dummy.**Objek "korban" selalu
  objek akun uji kedua kita. Tidak pernah data pengguna asli.
- **Disiplin manual bila program melarang otomasi**(preseden
  Basecamp: scanning/brute-force otomatis = diskualifikasi). Teknik
  burst, fuzzing ID, batching, dan race hanya dijalankan bila aturan
  tertulis program mengizinkannya; bila tidak, kelasnya dicatat
  sebagai lead berbasis baca-perilaku.
- **Scanner agresif dilarang sebagai setelan awal:**mulai dari mode
  pasif/safe (ZAP baseline / `-S`), dataset kecil dulu (kiterunner
  `routes-small`), konkurensi rendah. Cek DoS bawaan tool (graphql-cop
  alias overloading, field duplication, batch) wajib diexclude (`-e`)
  di konteks bounty. Fuzzing bervolume memicu throttling/WAF yang
  mengotori data ("endpoint tidak ada" vs "request diblokir" tak bisa
  dibedakan) selain risiko akun/IP diblokir. [RISET-4 §5.2]
- **Uji method/operasi tulis menargetkan low-priority objects**—
  jangan mengubah item kritis atau membuat record berlebihan di
  sistem produksi program. [PortSwigger, RISET-1 §2]
- **Race & flow abuse berhenti di demonstrasi terkecil**(§4.9–4.10):
  jumlah request minimal, entitlement milik sendiri, bukti ledger.
- **Rahasia yang ditemukan saat rekon**(API key di GitHub/Postman
  publik/bundle mobile): jangan dipakai untuk mengakses apa pun di
  luar yang diizinkan program; perlakukan sebagai kandidat yang
  wajib dibuktikan berdampak dalam pagar program, atau catat sebagai
  konteks. Memakai kredensial bocor milik pihak lain di luar scope
  bukan pengujian.
- **Muse tidak pernah submit laporan atas nama operator**— disiplin
  skill induk berlaku penuh.

## 8. Checklist ringkas (satu halaman, untuk di lapangan)

- [ ] Aturan program dibaca: scope API, larangan otomasi, batas rate,
      rules of engagement. Fase aktif dibuka operator untuk target ini?
- [ ] Dokumentasi + spec diburu (jalur resmi + strip base path);
      Postman publik dicek; JS diekstrak; GraphQL dideteksi.
- [ ] Rate limit + mekanisme auth tercatat sebagai data rekon.
- [ ] Inventaris endpoint bertanda sumber/versi/asal-klien; diff
      spec vs traffic selesai; PVE teridentifikasi; peta
      Producer→Consumer untuk PVE prioritas.
- [ ] Matriks peran × operasi untuk tiap PVE: anonim / A pemilik /
      B bukan pemilik / peran rendah / tenant lain — termasuk verb
      tulis dan method + content-type alternatif, objek prioritas
      rendah untuk uji tulis.
- [ ] Per kelas §4: BOLA (dua-user dari spec) · BFLA (delta UI-vs-API)
      · BOPLA baca (field-per-field) · auth/token (MUST RFC 9700
      dulu) · mass assignment (diff GET-vs-PATCH, valid vs invalid) ·
      GraphQL (fingerprint → skema → per-resolver → batching) ·
      WebSocket (per-pesan + reconnect) · paritas (diff antarversi) ·
      resource/flow (demonstrasi terkecil) · race (1 entitlement,
      N kecil, bukti ledger) · SSRF (baca-balik) · konsumsi pihak
      ketiga.
- [ ] Tiap kandidat: kontrol negatif tersimpan, aftermath di
      permukaan otoritatif, klasifikasi API1–API10 benar, kelas
      kehilangan dana + angka dampak tertulis, Gate 8 lolos.
- [ ] Daftar jangan-lapor §9 dicek sebelum kandidat naik tingkat.

## 9. Daftar jangan-lapor khas API

Setiap butir punya dasar sumber/disclosed; butir tanpa keduanya tidak
masuk daftar ini.

1. **Introspeksi GraphQL aktif sendirian**— ditutup Informative/None
   (Shopify); "security through obscurity" menurut graphql.org; alat
   recon, bukan temuan. [RISET-3 JL-1; RISET-1 §4]
2. **"Tidak ada rate limit" / tidak ada header rate-limit, tanpa
   dampak terdemonstrasi**— tanpa batas yang benar-benar terlampaui,
   saldo yang berubah, atau pembayaran ganda, ini low-confidence dan
   tidak dibayar. [RISET-3 JL-2]
3. **Spec/dokumentasi terbuka sendirian**— spec adalah peta, bukan
   temuan (konteks API9). Yang dilaporkan adalah operasi dari peta
   itu yang terbukti melanggar otorisasi/data — versi lama tanpa
   kontrol yang sama, endpoint debug/admin yang bisa dipanggil peran
   rendah. [RISET-4 §5.3]
4. **Enumerasi/ID sekuensial sendirian**— enumerabilitas tanpa
   kegagalan otorisasi bukan IDOR/BOLA. [RISET-3, sintesis pola 8]
5. **Field ekstra di respons yang memang publik menurut desain**,
   atau respons 200 berisi data kosong/teredaksi (= authZ bekerja
   diam-diam) — jebakan referensi famili 1, berlaku penuh di sini.
6. **Header keamanan hilang generik**(HSTS, content-type sniffing,
   dsb.) tanpa rantai dampak pada API-nya — kecuali konteks spesifik
   yang terbukti (mis. rangkaian Escape §4.6 butir 8, itupun sebagai
   pendukung temuan utama, bukan temuan berdiri sendiri).
7. **Deviasi SHOULD di RFC 9700 yang dilaporkan sebagai pelanggaran
   MUST**— salah level normatif adalah cacat laporan (§4.4).
8. **Klaim "safelist bypass" pada APQ-only**, dan **ketiadaan trusted
   documents pada API publik**— keduanya perilaku/desain yang sah
   menurut sumbernya. [RISET-1 §4]
9. **Sinyal scanner tanpa verifikasi manual**— "suspicious input
   transformation", klasifikasi "interesting", alert mentah ZAP/Burp:
   semuanya sinyal awal, bukan kerentanan. [RISET-1 §2]
10. **Perbedaan presentasi UI antar-klien tanpa perbedaan keputusan
    server**— yang dihitung keputusan server (jebakan referensi
    famili 13).
11. **Versi API lama yang masih hidup tetapi menegakkan kontrol yang
    sama**— "endpoint lama masih hidup" sendirian bukan temuan;
    buktikan selisih keputusannya. [referensi famili 13]
12. **Respons identik untuk ID apa pun**karena server membaca dari
    konteks sesi dan mengabaikan parameter ID — bukan BOLA.
    [referensi famili 1]

## 10. Status metode & gerbang pakai

### Bahan yang dipakai

**Resmi/otoritatif**[RISET-1]: OWASP API Security Project — Top 10
2023 + halaman kategori API1/2/3/5 (owasp.org/www-project-api-security/,
api-security.owasp.org); PortSwigger Web Security Academy — *API
testing*, *Server-side parameter pollution*, *GraphQL API
vulnerabilities* (portswigger.net/web-security); RFC 9700 OAuth 2.0
Security BCP (rfc-editor.org); OpenID Connect Core 1.0 §16
(openid.net); GraphQL Foundation — *Security* (graphql.org/learn);
Apollo Docs — *Persisted queries*.

**Praktisi terverifikasi**[RISET-2]: Corey Ball (*Hacking APIs*, No
Starch 2022; APIsec); APIsec University (kurikulum API Penetration
Testing + ASCP); Tristan Kalos & Antoine Carossio (Escape — riset
GraphQL berskala besar, BSidesSF/NYC, Kong); Nick Aleks & Dolev Farhi
(*Black Hat GraphQL*, No Starch 2023; graphw00f/DVGA); Alissa Knight
(*Scorched Earth*; riset FHIR; DEF CON/Money 20/20); Katie Paxton-Fear
(InsiderPhD; Intigriti/PortSwigger); Erez Yalon & Paulo Silva
(co-lead OWASP API Security Project); Ravid Mazon & Jay Chen (Unit 42
Palo Alto Networks — BOLABuster, DEF CON 32).

**Pola lapangan**[RISET-3]: 19 pola dari report disclosed+dibayar
yang halamannya benar-benar dibuka (PayPal, Snapchat, GitLab ×2,
MTN, Elastic, Helium, fabric.io, Reddit ×2, HackerOne ×4, Shopify,
Stripe, Reverb, Omise, DuckDuckGo) + 2 bukti jangan-lapor (Shopify
introspeksi Informative; Stripo rate-limit low-confidence).

**Rekon & tooling**[RISET-4]: PortSwigger (API testing + docs Burp
API scanning), OWASP WSTG v4.2 §4.12, OpenAPI Initiative, Postman
Docs, ZAP Docs, repo resmi Kiterunner/InQL/Clairvoyance/graphql-cop/
LinkFinder.

### Ditolak saat riset (dicatat agar tidak diangkat lagi tanpa bukti baru)

- **Inti Barbeau**— tidak ditemukan satu pun hasil keamanan yang
  bisa diverifikasi atas nama ini (kemungkinan salah eja/atribusi);
  tidak ada teknik yang diambil.
- **Dan Barahona sebagai praktisi individu**— rekam jejak publiknya
  eksekutif growth/marketing; institusinya dipakai lewat Corey Ball.
- **Leyla Mammadova; penulis anonim rxkov (dev.to) dan blog Yunolay;
  Bandana Kaur**— rekam jejak tidak memenuhi ambang praktisi terbukti
  putaran ini.
- **JSFinder; fork anton-kulyk/graphql-cop; klaim "WSTG v4.2 punya
  checklist REST lengkap"; daftar 30+ jalur Swagger blog sebagai
  "jalur resmi"**— lihat §5 dan RISET-4 §6.

### Status & gerbang promosi

Skill ini berstatus **KANDIDAT**. Promosi
mengikuti gerbang yang sama dengan modul lain di hunt-methodology:
sebuah pola naik status hanya bila ia menghasilkan (atau secara
terukur mencegah kesalahan pada) temuan nyata di target lapangan —
dicatat dengan tanggal, target, dan hasilnya di bagian ini. Sampai
saat itu, pola-pola di atas adalah hipotesis kerja bersumber kuat,
bukan metode rumah yang terbukti.

## Standar bukti seragam (mengalahkan checklist)

- **Impacts in Scope dicek SEBELUM kandidat dinilai**(G2-01): tanpa
  baris impact yang membayar = lead, sekuat apa pun mekanismenya.
- **Hanya akun sendiri + canary/dummy:**objek "korban" milik akun uji
  kedua, tak pernah data asli; ID sekuensial dibuktikan pasangan A/B +
  struktur ID, bukan enumerasi massal. Dua akun = bukti standar
  otorisasi; satu akun hampir selalu "informative".
- **Manual bila program melarang otomasi**(Basecamp: scanning/
  brute-force otomatis = diskualifikasi). Burst/fuzzing ID/batching/
  race hanya bila aturan tertulis mengizinkan; selain itu lead
  baca-perilaku.
- **Gate 8:**tracker repo (issue/PR/commit buka+tutup) + duplikat
  disclosed/hacktivity per root cause, sebelum validasi lolos.
- **Aftermath mutasi:**akibat teramati lewat baca normal (resource
  berubah, batas dicek ulang, payload ter-render); mutasi
  didokumentasikan, tak diulang demi bukti. HTTP 200 bukan bukti —
  bukti di permukaan otoritatif (ledger, daftar member, record
  terhapus terverifikasi sesi korban).
- **Eksekusi sisi-klien:**XSS dibuktikan eksekusi browser, bukan
  refleksi; penanda unik terikat canary kita, kontrol input jinak
  wajib tak menyala; tanpa itu tak naik `poc_verified`.
- **Kontrol negatif dulu, serangan kedua;**identifier dipanen sah
  (share link, daftar member, traffic/GET sendiri).
- Kandidat keluar Uji dalam dengan **tingkat validasi**
  (`poc_verified`/`replay_stable`/fork), **kelas kehilangan dana**
  (langsung/tidak langsung/tidak ada), **angka dampak terukur**—
  atau tetap lead.
