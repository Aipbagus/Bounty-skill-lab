# Metode Uji — web-api-audit

## Format paket uji

Setiap paket uji memakai identitas canary yang sama untuk uji dan kontrol.
Eksekusi hanya boleh dilakukan setelah host/path/lisensi scope dan dampak
uji terkonfirmasi. Semua isian `<...>` adalah placeholder dan tidak boleh
dijalankan sebagai URL/path nyata sampai diganti aset canary milik sendiri.

| Kolom | Arti |
|---|---|
| `kelas` | nomor dan nama kelas pada referensi detail |
| `invariant` | perilaku yang seharusnya selalu benar |
| `payload` | satu isian atau permintaan minimal yang mengubah satu variabel |
| `kontrol` | varian bersih atau nilai normal yang memakai jalur sama |
| `oracle` | ukuran status/isi/state yang membedakan uji dari kontrol |
| `batas` | aset, jumlah permintaan, dan dampak maksimum yang diizinkan |

## Routing paket ke kelas

| ID | Kelas/invariant | Metode dan referensi | Paket |
|---|---|---|---|
| WA-AUTH-01 | 11-14 — objek, fungsi, token, sesi milik identitas yang benar | `kelas-bola-mass.md`, `kelas-federasi-recovery.md`, `famili-otorisasi-identitas.md` | Otorisasi objek dan mass assignment |
| WA-AUTH-02 | 13-14 — JWT/OAuth/SAML/sesi menegakkan klaim dan siklus hidup yang benar | `kelas-federasi-recovery.md`, `famili-otorisasi-identitas.md` | Alg, `kid`, audience, issuer, replay, refresh, recovery |
| WA-EDGE-01 | 15-16 — state sekali-pakai dan interpreter terisolasi | `kelas-logika-injeksi.md` | Race, logika, SQL/NoSQL, SSTI, command |
| WA-FILE-01 | 20-21 — parsing dan penyimpanan file tidak melampaui sandbox | `kelas-browser-file.md`, `kelas-parser-graphql.md` | Traversal, upload, XXE, deserialisasi |
| WA-GQL-01 | 22 — GraphQL hanya mengembalikan field yang diizinkan | `kelas-parser-graphql.md`, `api-graphql-race-ssrf.md` | Introspeksi terbatas dan alias/batch canary |
| WA-CACHE-01 | 25 — respons cache terikat pada pemohon dan header yang berpengaruh | `famili-api-edge.md` | Cache dengan penanda |
| WA-XSS-01 | 18 — HTML/output canary tidak dieksekusi sebagai kode | `kelas-ssrf-xss.md` | Reflected/stored marker |
| WA-SQLI-01 | 16 — nilai pengguna tidak mengubah sintaks query | `kelas-logika-injeksi.md` | Boolean SQLi canary |
| WA-NOSQL-01 | 16 — operator data tidak mengubah predikat pencarian | `kelas-logika-injeksi.md` | Differential NoSQL |
| WA-SSRF-01 | 17 — URL outbound hanya memanggil target allowlisted/canary | `kelas-ssrf-xss.md` | Callback canary berpenanda |
| WA-REDIRECT-01 | 19 — redirect tidak melompati origin allowlist | `kelas-browser-file.md` | Open redirect canary |
| WA-PATH-01 | 20 — path hasil normalisasi tidak melampaui sandbox | `kelas-browser-file.md` | Traversal berkas canary |
| WA-SSTI-01 | 16 — input tidak dikompilasi sebagai template | `kelas-logika-injeksi.md` | Aritmetika SSTI canary |
| WA-CMD-01 | 16 — input tidak merangkum perintah shell | `kelas-logika-injeksi.md` | Command echo canary |
| WA-XXE-01 | 21 — parser XML tidak membawa entitas/berkas luar | `kelas-parser-graphql.md` | XXE/callback canary |
| WA-CORS-01 | 19 — pembaca lintas-origin hanya untuk origin sah | `kelas-browser-file.md` | Origin dan credentials |
| WA-HOST-01 | 19 — tautan/reset terikat host asli | `kelas-browser-file.md` | Host header canary |
| WA-UPLOAD-01 | 20 — tipe/nama file tidak melampaui penyimpanan yang diizinkan | `kelas-browser-file.md` | Upload dan nama ganda |
| WA-MASS-01 | 12 — field server-sensitive tidak diterima klien | `kelas-bola-mass.md` | Role/profile canary |
| WA-RACE-01 | 15 — batas sekali-pakai ditegakkan atomik | `kelas-logika-injeksi.md` | Gelombang terbatas pada kupon canary |
| WA-WEBSOCK-01 | 16 — koneksi persisten memakai origin/identitas yang sah | `api-graphql-race-ssrf.md` | Origin dan pesan canary |
| WA-CRYPTO-01 | 23 — token, signature, kunci, dan transport terikat algoritma/konteks yang benar | `kelas-kripto-proto.md` | Analisis offline token canary, pengikatan signature, konfigurasi TLS |
| WA-PROTO-01 | 39 — input objek tak tepercaya tidak memodifikasi prototype atau keputusan gadget | `kelas-kripto-proto.md` | Merge/set lokal dengan properti penanda, kontrol objek bersih |

## Prompt eksekusi per kelas

Payload, kontrol, dan oracle tiap ID di bawah dibuat menjadi prompt
operasional memakai generator bersama. Jalankan dari folder skill ini
setelah `scope.md` dan `canary.md` terisi; generator tidak mengirim
request. Prompt mengarahkan agent memilih tool yang tersedia dan
diizinkan, lalu berhenti bila izin atau batas uji tidak jelas.

```bash
python3 ../hunt-methodology/scripts/tool_prompt.py list --arena web-api-audit
python3 ../hunt-methodology/scripts/tool_prompt.py prompt web-api-audit WA-AUTH-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

ID yang sama dengan invariant serupa memakai satu prompt terarah, tetapi
varian endpoint/objek, payload dan kontrol tetap diambil dari referensi
kelas terkait. Tidak ada uji lintas-identitas tanpa izin eksplisit.

Urutan eksekusi: baselining → uji satu varian → kontrol tanpa varian →
pengulangan kecil untuk stabilitas → tangkap artefak teredaksi. Variasi
paralel/race dibatasi pada objek canary dan gelombang kecil sebagaimana
dicatat pada paket masing-masing.

## Click-path, kesiapan produksi, dan canary-watch
Audit click-path menelusuri tiap tombol sampai keadaan akhir untuk
bug antar-fungsi yang saling membatalkan. Audit kesiapan produksi
berbasis bukti lokal per lensa risiko, tanpa mengirim data repo
keluar. Canary-watch pasca-rilis membandingkan endpoint, aset,
error konsol, dan performa terhadap baseline sebelum rilis.
Perbandingan dilakukan pada fixture/build milik sendiri; fitur ini
tidak dijalankan otomatis oleh skrip repo.

## Webhook replay & GraphQL cost

- **Replay webhook:**webhook canary valid dikirim ulang persis dan timestamp digeser dalam toleransi; terbukti bila event diproses dua kali mengubah state. Kontrol: nonce/idempotency menolak replay.
- **GraphQL cost fan-out:**alias/fragment/interface berulang; terbukti bila cost terhitung di bawah ambang tapi resolver aktual melebihi batas. Kontrol: depth+complexity+resolver count memblokir.

## Metode tambahan

- **Multipart duplicate-part differential:**Aset/input: endpoint upload canary, body multipart dua part nama sama (part pertama lolos kebijakan tipe/ukuran, part kedua penanda yang melanggar). Kontrol negatif: satu part penanda yang sama ditolak kebijakan. Vonis: TERBUKTI bila validator menilai part pertama tetapi penyimpanan/pemrosesan memakai part kedua; tidak terbukti bila part terpilih konsisten di semua lapisan. Batas izin: akun/tenant canary sendiri, berkas penanda tak berbahaya.
- **HTTP/3 0-RTT replay:**Aset/input: endpoint POST pengubah state canary via HTTP/3, early-data 0-RTT request sendiri diputar ulang dalam jendela resumption. Kontrol negatif: request sama via 1-RTT/fresh key hanya diproses sekali. Vonis: TERBUKTI bila replay menimbulkan efek ganda (dua record/kredit canary); tidak terbukti bila 0-RTT ditolak untuk method pengubah state atau idempotency menahan. Batas izin: akun canary dan endpoint dalam scope saja, tanpa request pengguna lain.

## Metode tool — tool tipis

Prinsip: tiap tool punya beberapa jalur bukti beda; hasil tool mentah = lead,
vonis hanya bukti terukur + kontrol negatif bersih di aset canary in-scope.

- **Arjun **parameter tersembunyi beda metode HTTP (GET vs POST/JSON),
  parameter warisan v1 yang masih diterima v2, parameter debug/admin kamus kecil
  terkurasi. Kontrol: nama acak diam/ditolak. Vonis: parameter mengubah perilaku
  canary, terkonfirmasi manual, rate sopan.
- **ZAP **passive scan beda peran (sesi canary A vs anonim, diff
  alert/header), spider AJAX/SPA menemukan rute klien di luar HTML, automation
  plan YAML tetap sebagai regresi diff alert antarbuild. Kontrol: halaman publik
  sama, rute acak 404, plan sama di build lama tetap.
- **SecLists **kamus terkurasi per teknologi terdeteksi, kamus
  parameter dipanen dari nama field bundle canary sendiri, kalibrasi soft-404
  dengan kata mustahil. Kontrol: kata/nama acak diam, kata mustahil kedua sama.
- **gf **pola parameter sensitif (redirect/id/file) di URL arsip,
  pola endpoint debug/admin lama yang masih hidup, diff pola antarwaktu snapshot.
  Kontrol: URL tanpa parameter/path acak/snapshot lama tidak menghasilkan kandidat.
- **qsreplace **penanda unik per parameter untuk atribusi refleksi,
  matriks nilai batas (kosong/nol/negatif/panjang) satu variabel, dedupe bentuk
  URL sebelum fuzz. Kontrol: tanpa penanda diam, nilai normal baseline, daftar
  mentah berulang.
- **Interactsh **token per run per kelas uji untuk atribusi callback,
  beda jalur DNS vs HTTP callback yang benar-benar keluar, callback tertunda
  antrean/job. Kontrol: token menganggur/tanpa pemicu/jendela sama diam.
- **captcha-solver (aset canary sendiri saja):**tingkat lolos per
  jenis tantangan terukur vs ambang yang ditetapkan sebelum uji, reuse token di
  sesi kedua, token kedaluwarsa di luar jendela. Kontrol: tantangan mustahil
  gagal, token baru/segar normal.
- **sqlmap (hanya verifikasi dugaan yang sudah terkonfirmasi manual,
  level rendah, canary):**konfirmasi beda perilaku konsisten di luar output tool,
  beda konteks query vs body vs header, regresi dugaan lama di build baru.
  Kontrol: parameter/konteks jinak diam, build lama bereaksi.

## Metode tool — gau & dalfox

- **gau **endpoint arsip yang masih hidup vs mati, parameter
  terlupakan di URL lama, diff permukaan arsip antarwaktu. Kontrol: path
  acak mati, parameter tanpa nilai diam, snapshot lama tidak berubah.
- **dalfox **konteks refleksi per posisi, filter yang lolos
  sebagian, pemicu tersimpan dengan callback canary sendiri. Kontrol:
  penanda tanpa pemicu diam, konteks jinak tidak bereaksi.
- Tidak ada runner tool dalam paket ini. Perintah tool yang diizinkan
  harus ditinjau operator, dijalankan manual pada aset scope setelah
  canary siap, dan dicatat bersama kontrol; hasil mentah = lead.


## Templat uji siap pakai

Pakai penanda unik tiap putaran, misalnya `CANARY-7f3a`. Ganti
`<host>`, `<path>`, dan `<id-sendiri>` dengan aset in-scope dan objek
canary sendiri. Setiap isian uji wajib berpasangan dengan kontrolnya;
satu respons aneh tanpa kontrol hanya lead. Berhenti begitu dampak
terbukti pada canary sendiri — jangan lanjut ke data orang lain.

| ID | Kelas/invariant | Payload uji | Kontrol | Oracle terbukti |
|---|---|---|---|---|
| WA-XSS-01 | 18 — output canary tidak dieksekusi sebagai kode | `CANARY-7f3a"><svg onload=document.title='CANARY-7f3a'>` di field canary sendiri | teks `CANARY-7f3a` polos | judul berubah pada browser sendiri; pantulan saja = lead |
| WA-SQLI-01 | 16 — nilai pengguna tidak mengubah sintaks query | `<nilai-sendiri>' AND '1'='1` | `<nilai-sendiri>' AND '1'='2` | hasil true dan false berbeda konsisten dua kali |
| WA-NOSQL-01 | 16 — operator data tidak mengubah predikat pencarian | JSON `{"field":{"$ne":"CANARY-7f3a"}}` pada objek sendiri | `{"field":"CANARY-7f3a"}` | operator mengembalikan objek yang seharusnya tidak cocok |
| WA-SSRF-01 | 17 — URL outbound hanya boleh target allowlisted | `https://<domain-canary-sendiri>/CANARY-7f3a` | URL domain sendiri tanpa penanda | canary menerima request; catat waktu/IP/header |
| WA-REDIRECT-01 | 19 — redirect tidak melompati origin allowlist | `?next=https://<domain-canary-sendiri>/CANARY-7f3a` | `?next=/halaman-sendiri` | browser diarahkan keluar sesudah login/klik |
| WA-PATH-01 | 20 — path hasil normalisasi tidak melampaui sandbox | `?file=../canary-7f3a.txt` pada berkas penanda milik sendiri | `?file=canary-7f3a.txt` | berkas penanda luar folder terbaca |
| WA-SSTI-01 | 16 — input tidak dikompilasi sebagai template | `{{7*7}}` lalu `{{7*8}}` pada field templat sendiri | `7*7` sebagai teks | hasil 49 lalu 56, bukan teks mentah |
| WA-CMD-01 | 16 — input tidak merangkum perintah shell | nilai fixture sendiri + `; echo CANARY-7f3a` | nilai fixture polos | penanda keluar dari eksekusi, bukan pantulan |
| WA-XXE-01 | 21 — parser XML tidak membawa entitas/berkas luar | XML fixture dengan entitas ke `https://<domain-canary-sendiri>/CANARY-7f3a` | XML tanpa entitas | server memanggil penanda atau berkas canary terbaca |
| WA-CORS-01 | 19 — pembaca lintas-origin hanya untuk origin yang diizinkan | `Origin: https://canary-7f3a.example` | tanpa header Origin | `ACAO` memantulkan Origin dan credensial dibolehkan |
| WA-HOST-01 | 19 — tautan/reset terikat host asli | `Host: canary-7f3a.example` pada reset canary sendiri | Host asli | tautan mailbox canary memakai host penanda |
| WA-CACHE-01 | 25 — cache tidak memadukan respons antar-pemohon | `?cb=CANARY-7f3a` + `X-Canary: CANARY-7f3a` | URL unik lain tanpa header | permintaan kedua menerima salinan berpenanda |
| WA-UPLOAD-01 | 20 — tipe dan nama file tidak menyalahi penyimpanan | `canary-7f3a.svg` berisi teks penanda lalu varian nama ganda | berkas teks biasa | berkas tersaji/tereksekusi dengan tipe tidak seharusnya |
| WA-MASS-01 | 12 — field server-sensitive tidak boleh diterima klien | profil canary ditambah `"role":"canary-admin"` | profil tanpa field itu | field/peran istimewa berubah dan terbaca kembali |
| WA-RACE-01 | 15 — batas sekali-pakai ditegakkan atomik | dua redeem kupon canary bersamaan, maks 5 pasang | satu redeem normal | kupon dipakai dua kali atau saldo berubah ganda |
| WA-WEBSOCK-01 | 16 — koneksi persisten memakai origin dan identitas canary yang sah | Origin canary + token canary sendiri | Origin asli | koneksi diterima dan pesan canary terbaca |
| WA-CRYPTO-01 | 23 — material kriptografi dan token mematuhi algoritma/konteks yang diharapkan | analisis offline header/klaim token uji; konfigurasi TLS endpoint canary sendiri | token valid yang diterbitkan fixture dan sertifikat sah | verifier menerima token fixture saja; endpoint canary menolak konteks yang salah; rahasia tidak dicetak |
| WA-PROTO-01 | 39 — kunci input tidak mencemari objek lain atau mengubah gadget | fixture lokal menggabungkan `{"__proto__":{"canaryMarker":"CANARY-7f3a"}}` ke objek sekali pakai | `{"canaryField":"CANARY-7f3a"}` pada objek bersih | objek baru tidak mewarisi `canaryMarker`, prototype global tetap bersih; polusi tanpa dampak bukan temuan |

**WA-GQL-01 — GraphQL hanya mengembalikan field yang diizinkan.**
Mulai dari yang paling ringan:

```graphql
{ __typename }
{ __schema { queryType { name } } }
{ __type(name: "User") { fields { name } } }
```

Kontrolnya: query biasa milik aplikasi. Sinyal: skema/field
sensitif terbuka padahal aplikasi tidak memakainya, atau field
saran ejaan membocorkan nama field yang disembunyikan. Lanjut ke
alias/batch hanya pada query baca milik canary sendiri, jumlah kecil.

**WA-AUTH-02 — JWT hanya diterima untuk issuer/audience/alg/klaim yang sah.**
Kerjakan offline pada token canary sendiri dulu: baca header
dan klaim, catat `alg`, `kid`, masa berlaku. Varian uji (token
sendiri, endpoint baca sendiri): `alg` diganti `none` tanpa tanda
tangan; `kid` diisi penanda path; klaim peran diubah tanpa tanda
tangan ulang. Kontrol: token asli diterima, token rusak acak
ditolak. Sinyal: varian diterima sebagai identitas canary.

Otorisasi objek — // BACA SAJA SEMENTARA: uji A/B antar-identitas
tidak dieksekusi untuk saat ini. Yang dikerjakan hanya memetakan
endpoint × metode × ID objek canary dan menulis pasangan
permintaan yang akan diuji nanti; statusnya dicatat belum diuji
beralasan, lanjut metode lain.

**WA-AUTH-01 — objek/fungsi hanya dapat diakses identitas yang berhak.**
Petakan objek canary milik identitas A dan tulis pasangan permintaan
yang akan diuji ketika perintah operator mengizinkan uji lintas-identitas:

```http
GET /api/v1/<objek-canary>/<id-canary> HTTP/1.1
Authorization: Bearer <token-baca-sendiri-a>
X-Canary: CANARY-7f3a
```

Kontrol: token A yang membuat/memiliki objek menerima objek yang sama.
Varian hanya dipetakan dulu: tentukan metode/ID objek canary milik A
yang akan dipanggil oleh identitas B atau peran read-only milik sendiri.
Status varian dicatat `belum diuji beralasan`; jangan mengeksekusi
varian lintas-identitas di ronde baca-saja. Jangan gunakan objek/data
pengguna lain.

**WA-EDGE-01 — webhook dan state asinkron tidak diproses dua kali.**
Kiriman webhook canary yang sama ke fixture sendiri:

```text
event_id=evt-CANARY-7f3a
nonce=CANARY-7f3a
payload={"event":"canary.paid","amount":"1"}
signature=<signature-canary-sah>
```

Kontrol: kirim satu kali normal, catat satu state/receipt. Uji: ulang
byte permintaan persis yang sama. Sinyal: state canary berubah dua kali
atau receipt ganda. Berhenti sesudah dua percobaan kecil.

**WA-EDGE-01 — resource/flow abuse tidak melewati batas atomik.**
Gunakan objek canary tepat di bawah batas:

```text
resource=<kupon-canary-belum-terpakai>
balance=<saldo-canary-sebelum>
requests=2
same_payload=true
```

Kontrol: satu permintaan normal menghasilkan satu perubahan. Uji:
dua permintaan paralel terbatas pada kupon/saldo canary. Sinyal: dua
keberhasilan dan state ganda. Jangan gunakan endpoint pembayaran atau
volumetri produksi untuk menguji dampak finansial nyata.

Bentuk catatan tiap uji (satu blok per pasangan):

```text
kelas: <kelas>            penanda: CANARY-<acak>
uji:     <metode> <path>  isian: <persis, token diredaksi>
kontrol: <metode> <path>  isian: <persis, token diredaksi>
hasil uji: <status + potongan isi>   hasil kontrol: <status + isi>
vonis: terbukti / mati / belum — alasan satu baris
```
