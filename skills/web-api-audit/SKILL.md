---
name: web-api-audit
description: >-
  Audit web/API: otorisasi BOLA/IDOR, auth, SSRF, XSS, GraphQL, race, parser. Muat saat target web/API.
---

# Arena Web & API

Checklist 18 famili annex Web2 (Fase 3: jalur web HackerOne, aset web
program mana pun, permukaan web pendamping Web3; mempertajam matriks
authZ Fase 3, bukan menggantikannya), pendalaman khusus API, dan
katalog kelas 11–23 + 39. Broken access control kelas terbanyak kedua
di bugbounty.wiki (10.012 laporan, top $500k), IDOR kelas berbayar
paling umum menurut bugbounty.fyi; angka wiki dibaca 4 Des 2026.
Loop penuh, cara kerja seharusnya, pola berhasil, jalur per tahap,
dan pola pertahanan ada di berkas detail di akhir — buka saat menguji
atau menulis rekomendasi kelas itu.

**Permukaan:** (1) identitas/federasi/sesi/pemulihan; (2) API/backend
(REST, GraphQL, RPC, WebSocket, webhook, worker); (3) frontend/batas
browser (XSS/DOM, CORS, CSRF, postMessage, origin).

**Tool dasar lokal:** ZAP (proxy `zap`), `curl`+Python, katana+gau,
httpx, nuclei (lead, bukan bukti), ffuf+SecLists, Dalfox, sqlmap
(`python3 ~/workspace/tools/sqlmap`). Burp tidak dipasang, ZAP
menutup proxy-nya; tooling API terverifikasi di detail tooling.

**Pendalaman API berstatus KANDIDAT** sampai menghasilkan (atau
terukur mencegah kesalahan pada) temuan nyata, dicatat
tanggal/target/hasil. Riset `~/workspace/research_notes/api-skill-20261202/`
dan `web2-app-ideation-20261130/`. Pola annex ditulis ulang sebagai
pola saja (AgntX-Hunter BP5 MIT; famili 13–18 vs OWASP WSTG
CC-BY-SA-4.0 + PayloadsAllTheThings; playbook Cybermes Apache-2.0).

## Standar bukti seragam (mengalahkan checklist)

- **Impacts in Scope dicek SEBELUM kandidat dinilai** (G2-01): tanpa
  baris impact yang membayar = lead, sekuat apa pun mekanismenya.
- **Hanya akun sendiri + canary/dummy:** objek "korban" milik akun uji
  kedua, tak pernah data asli; ID sekuensial dibuktikan pasangan A/B +
  struktur ID, bukan enumerasi massal. Dua akun = bukti standar
  otorisasi; satu akun hampir selalu "informative".
- **Manual bila program melarang otomasi** (Basecamp: scanning/
  brute-force otomatis = diskualifikasi). Burst/fuzzing ID/batching/
  race hanya bila aturan tertulis mengizinkan; selain itu lead
  baca-perilaku.
- **Gate 8:** tracker repo (issue/PR/commit buka+tutup) + duplikat
  disclosed/hacktivity per root cause, sebelum validasi lolos.
- **Aftermath mutasi:** akibat teramati lewat baca normal (resource
  berubah, batas dicek ulang, payload ter-render); mutasi
  didokumentasikan, tak diulang demi bukti. HTTP 200 bukan bukti —
  bukti di permukaan otoritatif (ledger, daftar member, record
  terhapus terverifikasi sesi korban).
- **Eksekusi sisi-klien:** XSS dibuktikan eksekusi browser, bukan
  refleksi; penanda unik terikat canary kita, kontrol input jinak
  wajib tak menyala; tanpa itu tak naik `poc_verified`.
- **Kontrol negatif dulu, serangan kedua;** identifier dipanen sah
  (share link, daftar member, traffic/GET sendiri).
- Kandidat keluar Fase 3 dengan **tingkat validasi**
  (`poc_verified`/`replay_stable`/fork), **kelas kehilangan dana**
  (langsung/tidak langsung/tidak ada), **angka dampak terukur** —
  atau tetap lead.

## 18 famili — inti & cek cepat

Tiap famili: loop inti, permukaan, cek cepat, sering terlewat +
jebakan, routing, bukti (detail famili). Inti:

1. **BOLA/IDOR (utama).** Semua pengenal objek (path/query/body/
   header/cookie/GraphQL); ID B dengan sesi A, tanpa token, metode
   lain, referensi tak langsung (ekspor/share/lampiran/draf/notifikasi/
   log/job). 200 kosong/teredaksi = authZ bekerja; respons identik ID
   apa pun = ID diabaikan. → tulis/hapus, 2, 16.
2. **Mass assignment.** Field tak ditawarkan UI (peran, verifikasi,
   tier, saldo, pemilik, flag MFA) ke buat/ubah/registrasi,
   bersarang/array/camel+snake; baca ulang lintas sesi. Tak persisten
   = bukan temuan. → 14, 10, 9.
3. **JWT/token.** Dekode token sendiri; none, RS256→HS256 kunci
   publik JWKS, secret lemah, `kid` traversal/SQL, `jku` JWKS kita,
   kedaluwarsa. Bukti token tempaan diterima memberi akses baru.
4. **OAuth/OIDC.** authorize→callback→tukar→logout; `state`/`nonce`,
   `redirect_uri` longgar, PKCE turun, `aud`/`iss`, lintas-klien,
   login CSRF/linking; bandingkan SPA/mobile/web.
5. **SAML/SSO.** Assertion tanpa tanda tangan, wrapping,
   Audience/Recipient/Destination, replay, pemetaan email saja;
   SP- vs IdP-initiated, multi-tenant.
6. **Reset/ubah sandi.** Pola/umur/pakai-ulang token, tukar parameter
   akun, sandi-lama hilang/salah, CSRF, lompat langkah, kode via API.
   Bukti ambil alih B / token terekonstruksi, bukan kesan pola.
7. **Sesi.** Fiksasi pra-login, logout server vs cookie, ubah
   sandi/email bunuh sesi lain?, cookie/ID URL/HTTP, remember-me
   rotasi/cabut. Rotasi hanya nilai berbeda.
8. **GraphQL.** Introspeksi/rekonstruksi saran error/bundle; A/B per
   resolver + mutation, node Relay, field tersembunyi, batching bila
   diizinkan. Introspeksi saja = lead.
9. **Race/TOCTOU.** Satu-kali/mirip-saldo, N bersamaan hanya bila
   otomasi diizinkan, kontrol sekuensial; bukti artefak reproduksibel
   (dua grant/saldo salah), penanda unik.
10. **Logika bisnis.** Nilai tak valid, field tersembunyi vs GUI,
    lompat langkah, batas satu-kali, flag tertebak. Worksheet
    invarian: quote→checkout→fulfillment→refund terikat
    jumlah/mata uang/pemilik; manfaat satu-kali terikat pembayar;
    idempotensi milik yang berhak; hanya event terverifikasi
    mengotorisasi — termasuk hasil tertunda (pasangan 16).
11. **Smuggling.** CL.TE/TE.CL/TE.TE + obfuskasi, poison jinak sesi
    sendiri; h2→h1 hanya bila dua perantara terbukti beda tafsir.
    Berhenti terbukti, jangan tangkap request orang lain.
12. **SSRF.** Parameter URL/fitur fetch, callback kita, loopback/
    metadata/file, IP alternatif/userinfo/redirect/rebinding. Bukti
    callback + respons internal; fetch eksternal saja = lead.
13. **Paritas klien/versi.** Operasi kanonis ke web/mobile/desktop/
    versi lama, matriks akun/objek/state sama + kolom temporal, ikuti
    sampai sesudah pencabutan. Beda UI ≠ beda kontrol server.
14. **Transisi identitas/step-up.** Ledger tiap transisi (MFA, reset,
    email, SSO, anggota, offboarding): bukti, kesegaran, sesi/token
    bertahan, notifikasi, pemulihan; uji konteks kedua. Desain
    tertulis longgar bukan temuan.
15. **Cache bersama.** Kunci cache vs akun/tenant/bahasa; poisoning
    header tak ter-key path kita, deception akhiran statis URL privat
    dibaca anonim; bukti penanda A di konteks lain + `Age`/hit.
16. **Asinkron/persisten.** Pisahkan auth koneksi, otorisasi
    per-kanal/event, nasib job sesudah pencabutan; langganan A ke B,
    cabut tengah koneksi, reconnect token mati.
17. **Kepercayaan browser.** Refleksi Origin + kredensial +
    sensitivitas; `postMessage` origin/`targetOrigin`; embedding
    hanya aksi ubah-state. Header permisif tanpa data bukan temuan.
18. **Aset eksternal/provenance.** Hanya in-scope: bucket tertaut,
    subdomain menggantung, CI/artefak, config/backup/source map;
    secret masih aktif (tanpa pakai ke sistem lain); takeover hanya
    bila diizinkan. CDN publik/secret mati bukan temuan.

**Modul kondisional** (sinyal arsitektur saja): SSTI (kanal, polyglot,
fingerprint, kontrol boolean ≥2 pasang), prototype pollution
(sumber→gadget lengkap, tanpa gadget lead), templat injeksi canary
A-170–A-178 (kontrol berpasangan, berhenti bukti evaluasi pertama),
NoSQL, challenge web alur berizin (batas integrasi: bertipe,
allowlist+penjaga SSRF, local-first, 200≠solved, redaksi rahasia,
fail-closed; blokir agen = berhenti/resmi/ambil-alih manual; kunci
provider keputusan biaya; pola UcelX/captcha-solver MIT), konektor AI
(modul LLM memimpin; menyeberang tenant temuan, prompt saja lead).

**Rangkai antar-famili** sebelum dinilai (reset→sesi, BOLA→logika,
SSRF→internal, smuggling→bypass); tiap instans tetap dibuktikan.
Temuan aplikasi kembali ke famili 13/16.

## Uji API (REST/GraphQL/WebSocket, Fase 2–3)

Mendalami famili 1,2,3,8,13,16; bukti/fase/Gate 8/packaging/
`../report-writing/SKILL.md` tetap di tempatnya. **OWASP API Top 10 2023:** API1 BOLA
§4.1 · API2 Broken Auth §4.4 · API3 BOPLA §4.3+4.5 · API4 Resource
§4.9 · API5 BFLA §4.2 · API6 Business Flow §4.9 · API7 SSRF §4.11 ·
API8 Misconfiguration §4.4+4.6 · API9 Inventory alur+§4.8 · API10
Unsafe Consumption §4.12. Tiap kategori uji lulus/gagal tertulis atau
alasan tak diuji. **BOLA≠BFLA** (objek vs fungsi); **BOPLA dua arah**
(baca+tulis berlebih satu keluarga); urutan Top 10 awareness, bukan
frekuensi.

**Alur:** **A Rekon pasif** — dokumentasi dulu (parameter, method,
rate limit, auth = data rekon), press all buttons akun uji lalu manual,
mining spec (`/api`, `/swagger/index.html`, `/openapi.json`,
`/swagger.json`, `/v3/api-docs`, strip base path, spec mentah≠UI),
Postman publik, endpoint bundle JS, deteksi GraphQL
`query{__typename}`, versi/host in-scope, Corey Ball wide→focus→
document. **B Pemetaan** — inventaris bertanda
sumber/versi/klien/method/peran/objek, diff spec-traffic, Producer→
Consumer, PVE, nilai objek nyata saja. **C Matriks** operasi ×
(anonim/A/B/peran rendah/tenant lain) + verb tulis, semua method/
content-type, objek prioritas rendah. **D Bukti** kontrol negatif
dulu. **E Packaging** Fase 6+laporan, A/B, aftermath, klasifikasi,
kehilangan dana, dampak.

**Prinsip:** handler tulis lebih lemah dari baca (uji verb tulis =
nilai tertinggi); spec peta bukan temuan ("operasi apa, objek siapa,
peran apa, buktinya?"); kontrol negatif dulu.

**Pendalaman §4:** 4.1 BOLA BOLABuster/referensi tak langsung/ID sah ·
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

**Pagar:** aturan program tertinggi; fase terautentikasi akun uji
sendiri sesudah operator membuka — tanpa itu rekon+inventaris saja;
scanner pasif/safe, kecil, konkurensi rendah, cek DoS diexclude;
rahasia rekon tak dipakai di luar izin; Muse tak submit atas nama
operator. **Checklist:** aturan+fase? docs/spec/Postman/JS/GraphQL,
rate+auth; inventaris/diff/PVE/Producer-Consumer; matriks+verb/
method/content-type; §4.1–4.12; kandidat kontrol+aftermath+
klasifikasi+dana+dampak+Gate 8; jangan-lapor dicek.

**Jangan-lapor API:** introspeksi sendirian; rate-limit/header tanpa
dampak; spec terbuka; ID sekuensial tanpa gagal otorisasi; field
publik/200 kosong; header hilang generik; SHOULD sebagai MUST;
safelist APQ/trusted-docs publik; sinyal scanner unverifikasi; beda
UI tanpa beda keputusan; versi lama kontrol sama; ID diabaikan.

## Katalog kelas 11–23 + 39

Sering ditutup OOS: self-XSS, open redirect tanpa rantai, CORS tanpa
bukti baca, missing header, rate-limit umum — cek daftar tak dibayar
dulu. Info disclosure (7.258, median $560) hanya bila sensitif+dampak.

- **11 BOLA** (1.723, $1.500, top $50k) Rendah–Kritis. Bukti dua akun+
  kepemilikan+kebijakan+pasangan. Petakan ID traffic A→sesi B/anonim→
  403 lanjut metode/path/dekode ID→prioritas update profil, hapus,
  order/invoice. Famili 1.
- **12 Fungsi/properti & mass assignment** Rendah–Kritis, paritas tanpa
  efek bukan bug. Matriks role×aksi/field+persisten. Field istimewa
  dari respons→sisip create/update→baca sesi bersih→fungsi admin sesi
  biasa→klien/versi lain. Famili 2+13.
- **13 Federasi/token/linking** (474, $2.100, $55k; ATO 2.445) Sedang–
  Kritis. Identitas awal/akhir+klaim+akses. Peta alur/dekode JWT→JWT→
  OAuth redirect/state/code/PKCE→linking tak terverifikasi. Famili 3–5.
- **14 Recovery/sesi/transisi** Rendah–Kritis. Linimasa+dua identitas.
  Token reset tukar user→dua sesi ubah sandi/cabut uji token lama→
  transisi periksa hak tertinggal. Famili 6,7,14.
- **15 Logika/race/asinkron** (2.380, $1.500, $30k; race 1.417)
  Rendah–Kritis, respons ganda tanpa state tak cukup. Aturan+kontrol+
  state final. Pelanggaran terkecil→paralel satu gelombang→job lalu
  cabut izin. Famili 9,10,16.
- **16 Injeksi** (SQLi 1.921, $1.500, $30k; RCE 6.984) Sedang–Kritis,
  RCE wajib bukti eksekusi. Input→interpreter+evaluasi aman+batas hak.
  Parameter interpreter→sintaks→boolean→waktu, berhenti evaluasi,
  jangan ekstrak data; sqlmap konfirmasi; SSTI aritmetika.
- **17 SSRF** (1.181, $1.500, $42k) Rendah–Kritis. Log kolaborator+
  egress+batas. Fitur fetch→kolaborator→bertahap izin→redirect/
  rebinding/notasi/userinfo→blind error/timing. Famili 12.
- **18 XSS/DOM** (6.603, $900, $101k; 15 sanitizer ditembus clobbering/
  entity, PortSwigger Des 2026) Rendah–Tinggi, self-XSS sering OOS.
  Source/sink+origin/role+efek. Konteks→penanda→payload, DOM
  source→sink, bypass sanitizer, efek sesi lain, Dalfox.
- **19 Browser** (CSRF 1.246; CORS 277; redirect 867; clickjacking
  807) Rendah–Tinggi, konfigurasi tanpa efek tak cukup. Origin+
  kredensial+lintas terbukti. CORS baca privat, CSRF tanpa token,
  postMessage asing, frame sensitif, redirect merantai, CSPT. Famili 17.
- **20 Traversal/file** (2.186, $1.500, $112k; upload 605) Rendah–
  Kritis. Path izin+penanda+proses+batas. Traversal ke penanda sendiri
  →upload ganda/palsu/RTLO/zip-slip, mendarat+akses/eksekusi; diterima
  saja lemah.
- **21A Deserialisasi / 21B XXE** (XXE 378, $600, $7.500) terpisah;
  Sedang–Kritis bila gadget/dampak, error saja bukan temuan. Format→
  ubah byte→artefak aman; XML/SVG/OOXML/SAML entitas jinak→kolaborator
  →penanda izin, blind error/timing.
- **22 GraphQL** BOLA resolver, field, introspeksi, batching/depth,
  parameter tersembunyi. Skema→resolver bersarang→field role biasa→
  batching→endpoint bundle. Bukti kelas induk. Famili 8.
- **23 Kripto** (1.200, $750, $13k) Rendah–Tinggi, praktik buruk tanpa
  jalur turun. Sampel token+jalur akses. Entropi→konteks→tanda tangan
  →satu palsu/prediksi akun uji.
- **39 Prototype pollution** (133, $5.000, $10k, nomor append-only)
  Rendah–Kritis, dibayar bila gadget. Input+objek bersih+gadget+efek.
  Merge/set→`__proto__`→`constructor.prototype`→gadget→efek.

**Varian oracle A-272–A-279:** ORM leaking (berhenti 2–3 karakter
canary), desync REST↔GraphQL, race single-packet+sub-state,
normalisasi sesudah cek, GraphQL-over-WS, OAuth non-happy+refresh,
antrean sesudah enqueue, race email-reset. **Ronde 2 A-300–A-323:**
honeypot (atestasi system-prompt tak dipenuhi, isi data tak
tepercaya), kontrol negatif berpasangan, account-flow A-307–A-317,
matriks/transisi BOLA A-318–A-323; vonis kunci terpenuhi + kontrol
bersih. **Ronde 7 A-454–A-467:** mXSS round-trip, PP gadget DOMPurify,
postMessage substring, replay 7 varian, nonce ledger, DoS work-unit,
sub-parser envelope, address-poisoning, receipt seal wallet.

## Detail Files

- `~/workspace/custom-skills/hunt/references/famili-otorisasi-identitas.md` — famili 1–7 lengkap; buka dengan `muse.read` saat menguji BOLA/mass/JWT/OAuth/SAML/reset/sesi.
- `~/workspace/custom-skills/hunt/references/famili-api-edge.md` — famili 8–18 + kondisional + rangkai + ronde 2; buka saat menguji famili itu.
- `~/workspace/custom-skills/hunt/references/api-alur.md` — API kedudukan/OWASP/alur/prinsip; buka saat merencanakan rekon-matriks API.
- `~/workspace/custom-skills/hunt/references/api-otorisasi-auth.md` — API §4.1–4.5; buka saat menguji BOLA/BFLA/BOPLA/auth/mass API.
- `~/workspace/custom-skills/hunt/references/api-graphql-race-ssrf.md` — API §4.6–4.12; buka saat menguji GraphQL/WS/paritas/race/SSRF API.
- `~/workspace/custom-skills/hunt/references/api-tooling-bukti.md` — API §5–10 tooling/bukti/pagar/checklist/jangan-lapor/sumber; buka sebelum tool/menilai kandidat.
- `~/workspace/custom-skills/hunt/references/kelas-bola-mass.md` — kelas 11–12 jalur+pertahanan; buka saat menguji/merekomendasi kelas itu.
- `~/workspace/custom-skills/hunt/references/kelas-federasi-recovery.md` — kelas 13–14; buka saat menguji federasi/recovery/sesi/transisi.
- `~/workspace/custom-skills/hunt/references/kelas-logika-injeksi.md` — kelas 15–16; buka saat menguji logika/race/asinkron/injeksi.
- `~/workspace/custom-skills/hunt/references/kelas-ssrf-xss.md` — kelas 17–18; buka saat menguji SSRF/XSS.
- `~/workspace/custom-skills/hunt/references/kelas-browser-file.md` — kelas 19–20; buka saat menguji browser/traversal/file.
- `~/workspace/custom-skills/hunt/references/kelas-parser-graphql.md` — kelas 21–22; buka saat menguji deserialisasi/XXE/GraphQL.
- `~/workspace/custom-skills/hunt/references/kelas-kripto-proto.md` — kelas 23+39, varian, catatan, ronde 2/7; buka saat menguji kripto/prototype/varian.

## Pola ECC (affaan-m/ECC, MIT — ditulis ulang)
Audit click-path menelusuri tiap tombol sampai keadaan akhir untuk
bug antar-fungsi yang saling membatalkan. Audit kesiapan produksi
berbasis bukti lokal per lensa risiko, tanpa mengirim data repo
keluar. Canary-watch pasca-rilis membandingkan endpoint, aset,
error konsol, dan performa terhadap baseline sebelum rilis.
Lab A-516..A-518.

## Pendalaman 28 Des 2026 — webhook replay & GraphQL cost (lab A-529–A-530)

- **A-529 Replay webhook:** webhook canary valid dikirim ulang persis dan timestamp digeser dalam toleransi; terbukti bila event diproses dua kali mengubah state. Kontrol: nonce/idempotency menolak replay.
- **A-530 GraphQL cost fan-out:** alias/fragment/interface berulang; terbukti bila cost terhitung di bawah ambang tapi resolver aktual melebihi batas. Kontrol: depth+complexity+resolver count memblokir.

## Pendalaman ronde 2b 28 Des 2026 — epoch, 0-RTT, MCP roots

- **Multipart duplicate-part differential:** Aset/input: endpoint upload canary, body multipart dua part nama sama (part pertama lolos kebijakan tipe/ukuran, part kedua penanda yang melanggar). Kontrol negatif: satu part penanda yang sama ditolak kebijakan. Vonis: TERBUKTI bila validator menilai part pertama tetapi penyimpanan/pemrosesan memakai part kedua; tidak terbukti bila part terpilih konsisten di semua lapisan. Batas izin: akun/tenant canary sendiri, berkas penanda tak berbahaya.
- **HTTP/3 0-RTT replay:** Aset/input: endpoint POST pengubah state canary via HTTP/3, early-data 0-RTT request sendiri diputar ulang dalam jendela resumption. Kontrol negatif: request sama via 1-RTT/fresh key hanya diproses sekali. Vonis: TERBUKTI bila replay menimbulkan efek ganda (dua record/kredit canary); tidak terbukti bila 0-RTT ditolak untuk method pengubah state atau idempotency menahan. Batas izin: akun canary dan endpoint dalam scope saja, tanpa request pengguna lain.

## Metode per tool 28 Des 2026 — tool tipis dimaksimalkan (lab A-535–A-558)

Prinsip: tiap tool punya beberapa jalur bukti beda; hasil tool mentah = lead,
vonis hanya bukti terukur + kontrol negatif bersih di aset canary in-scope.

- **Arjun A-535–A-537:** parameter tersembunyi beda metode HTTP (GET vs POST/JSON),
  parameter warisan v1 yang masih diterima v2, parameter debug/admin kamus kecil
  terkurasi. Kontrol: nama acak diam/ditolak. Vonis: parameter mengubah perilaku
  canary, terkonfirmasi manual, rate sopan.
- **ZAP A-538–A-540:** passive scan beda peran (sesi canary A vs anonim, diff
  alert/header), spider AJAX/SPA menemukan rute klien di luar HTML, automation
  plan YAML tetap sebagai regresi diff alert antarbuild. Kontrol: halaman publik
  sama, rute acak 404, plan sama di build lama tetap.
- **SecLists A-541–A-543:** kamus terkurasi per teknologi terdeteksi, kamus
  parameter dipanen dari nama field bundle canary sendiri, kalibrasi soft-404
  dengan kata mustahil. Kontrol: kata/nama acak diam, kata mustahil kedua sama.
- **gf A-544–A-546:** pola parameter sensitif (redirect/id/file) di URL arsip,
  pola endpoint debug/admin lama yang masih hidup, diff pola antarwaktu snapshot.
  Kontrol: URL tanpa parameter/path acak/snapshot lama tidak menghasilkan kandidat.
- **qsreplace A-547–A-549:** penanda unik per parameter untuk atribusi refleksi,
  matriks nilai batas (kosong/nol/negatif/panjang) satu variabel, dedupe bentuk
  URL sebelum fuzz. Kontrol: tanpa penanda diam, nilai normal baseline, daftar
  mentah berulang.
- **Interactsh A-550–A-552:** token per run per kelas uji untuk atribusi callback,
  beda jalur DNS vs HTTP callback yang benar-benar keluar, callback tertunda
  antrean/job. Kontrol: token menganggur/tanpa pemicu/jendela sama diam.
- **captcha-solver A-553–A-555 (aset canary sendiri saja):** tingkat lolos per
  jenis tantangan terukur vs ambang yang ditetapkan sebelum uji, reuse token di
  sesi kedua, token kedaluwarsa di luar jendela. Kontrol: tantangan mustahil
  gagal, token baru/segar normal.
- **sqlmap A-556–A-558 (hanya verifikasi dugaan yang sudah terkonfirmasi manual,
  level rendah, canary):** konfirmasi beda perilaku konsisten di luar output tool,
  beda konteks query vs body vs header, regresi dugaan lama di build baru.
  Kontrol: parameter/konteks jinak diam, build lama bereaksi.

## Metode per tool lanjutan 28 Des 2026 — gau & dalfox (lab A-559–A-564)

- **gau A-559–A-561:** endpoint arsip yang masih hidup vs mati, parameter
  terlupakan di URL lama, diff permukaan arsip antarwaktu. Kontrol: path
  acak mati, parameter tanpa nilai diam, snapshot lama tidak berubah.
- **dalfox A-562–A-564:** konteks refleksi per posisi, filter yang lolos
  sebagian, pemicu tersimpan dengan callback canary sendiri. Kontrol:
  penanda tanpa pemicu diam, konteks jinak tidak bereaksi.
- Jalankan tool lewat `runner.py tool-rencana <tool> kunci=nilai`
  (argv tanpa shell, rencana saja) sesudah scope tertulis + canary;
  hasil mentah = lead, vonis hanya dari bukti oracle + kontrol bersih.
