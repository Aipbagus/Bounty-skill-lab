# Metode Uji — web-api-audit

## Click-path, kesiapan produksi, dan canary-watch
Audit click-path menelusuri tiap tombol sampai keadaan akhir untuk
bug antar-fungsi yang saling membatalkan. Audit kesiapan produksi
berbasis bukti lokal per lensa risiko, tanpa mengirim data repo
keluar. Canary-watch pasca-rilis membandingkan endpoint, aset,
error konsol, dan performa terhadap baseline sebelum rilis.
Lab ...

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
- Jalankan tool lewat `runner.py tool-rencana <tool> kunci=nilai`
  (argv tanpa shell, rencana saja) sesudah scope tertulis + canary;
  hasil mentah = lead, vonis hanya dari bukti oracle + kontrol bersih.


## Templat uji siap pakai

Pakai penanda unik tiap putaran, misalnya `CANARY-7f3a`. Ganti
`<host>`, `<path>`, dan `<id-sendiri>` dengan aset in-scope dan objek
canary sendiri. Setiap isian uji wajib berpasangan dengan kontrolnya;
satu respons aneh tanpa kontrol hanya lead. Berhenti begitu dampak
terbukti pada canary sendiri — jangan lanjut ke data orang lain.

| Kelas | Isian uji | Kontrol pasangan | Sinyal terbukti |
|---|---|---|---|
| XSS pantul/simpan | `CANARY-7f3a"><svg onload=document.title='CANARY-7f3a'>` di field canary sendiri | teks `CANARY-7f3a` polos | judul halaman berubah jadi penanda di browser sendiri; pantulan teks saja = lead |
| SQLi boolean | `<nilai-sendiri>' AND '1'='1` | `<nilai-sendiri>' AND '1'='2` | hasil pertama sama dengan nilai asli, kedua kosong/beda konsisten dua kali |
| NoSQL operator | JSON `{"field":{"$ne":"CANARY-7f3a"}}` pada pencarian objek sendiri | `{"field":"CANARY-7f3a"}` | operator diterima dan mengembalikan objek canary yang seharusnya tidak cocok |
| SSRF | parameter URL diisi `https://<domain-canary-sendiri>/CANARY-7f3a` | URL domain sendiri tanpa penanda | server target memanggil penanda; catat waktu, IP sumber, header |
| Open redirect | `?next=https://<domain-canary-sendiri>/CANARY-7f3a` | `?next=/halaman-sendiri` | browser diarahkan keluar ke domain canary sesudah login/klik |
| Path traversal | `?file=../canary-7f3a.txt` (berkas penanda yang kita tanam) | `?file=canary-7f3a.txt` | isi berkas penanda di luar folder yang diizinkan terbaca |
| SSTI | `{{7*7}}` lalu `{{7*8}}` di field templat sendiri | `7*7` sebagai teks | keluaran 49 lalu 56 mengikuti hitungan, bukan teks mentah |
| Injeksi perintah | nilai fixture sendiri + `; echo CANARY-7f3a` | nilai fixture polos | penanda muncul sebagai keluaran perintah, bukan pantulan input |
| XXE | dokumen XML fixture dengan entitas eksternal ke `https://<domain-canary-sendiri>/CANARY-7f3a` | XML sama tanpa entitas eksternal | server mengambil penanda atau isi berkas penanda lokal terbaca |
| CORS | header `Origin: https://canary-7f3a.example` | tanpa header Origin | respons memantulkan Origin itu + `Access-Control-Allow-Credentials: true` |
| Host header | `Host: canary-7f3a.example` pada permintaan reset akun canary sendiri | Host asli | tautan reset yang diterima mailbox canary memakai host penanda |
| Cache | URL unik `?cb=CANARY-7f3a` + header penanda `X-Canary: CANARY-7f3a` | URL unik lain tanpa header | permintaan kedua tanpa header menerima salinan berpenanda |
| Upload | berkas `canary-7f3a.svg` berisi teks penanda, lalu varian ekstensi ganda | berkas teks biasa | berkas tersaji dengan tipe/eksekusi yang tidak seharusnya di akun sendiri |
| Mass assignment | update profil canary sendiri ditambah `"role":"canary-admin"` | update profil tanpa field itu | peran/field istimewa berubah dan terbaca kembali |
| Race | dua permintaan redeem kupon canary sendiri dikirim bersamaan, maks 5 pasang | satu permintaan redeem | kupon terpakai dua kali; saldo/kuota canary berubah ganda |
| WebSocket | handshake dengan `Origin: https://canary-7f3a.example` + token canary sendiri | Origin asli | koneksi diterima dan pesan canary sendiri terbaca |

GraphQL — mulai dari yang paling ringan:

```graphql
{ __typename }
{ __schema { queryType { name } } }
{ __type(name: "User") { fields { name } } }
```

Kontrolnya: query biasa milik aplikasi. Sinyal: skema/field
sensitif terbuka padahal aplikasi tidak memakainya, atau field
saran ejaan membocorkan nama field yang disembunyikan. Lanjut ke
alias/batch hanya pada query baca milik canary sendiri, jumlah kecil.

JWT — kerjakan offline pada token canary sendiri dulu: baca header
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

Bentuk catatan tiap uji (satu blok per pasangan):

```text
kelas: <kelas>            penanda: CANARY-<acak>
uji:     <metode> <path>  isian: <persis, token diredaksi>
kontrol: <metode> <path>  isian: <persis, token diredaksi>
hasil uji: <status + potongan isi>   hasil kontrol: <status + isi>
vonis: terbukti / mati / belum — alasan satu baris
```
