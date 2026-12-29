# Detail Famili 1–7 — Otorisasi & Identitas

Checklist famili referensi Web2: BOLA, mass assignment, JWT, OAuth/OIDC, SAML, reset, sesi. Dibuka dari `../web-api-audit/SKILL.md` saat menguji famili tersebut; di bawah ini asal pola, playbook lima bagian, dan standar bukti seragam versi penuh (ringkasannya di berkas utama).

---

# Checklist Uji per Famili

Pola dari AgntX-Hunter (BP5, MIT) setelah inspeksi
penuh — pola saja, ditulis ulang dalam format dan istilah pipeline
kita; tidak ada kode atau file dari paket itu yang diambil atau
dijalankan.

Perluasan (famili 13–18, perluasan famili 10–11, dan modul
kondisional di akhir): disusun dari analisis API berbayar atas gap
referensi ini, diverifikasi silang ke OWASP WSTG (CC-BY-SA-4.0) dan logika
deteksi PayloadsAllTheThings — pola saja, ditulis ulang dalam format
kita; tidak ada teks atau payload yang disalin. Catatan riset:
`~/workspace/research_notes/web2-app-ideation-20261130/`.

Referensi ini dipakai di **Uji dalam**untuk target Web2: jalur web HackerOne,
aset web di program mana pun, dan permukaan web pendamping target Web3.
Ia mempertajam matriks authZ Uji dalam per kelas kelemahan — bukan
menggantikannya. Tiap famili berisi: loop uji inti, permukaan yang
sering terlewat, dan jebakan false positive. Payload dan contoh di
lapangan tetap tunduk pada aturan program yang sedang dikerjakan.

**Penggalian API:**untuk target yang permukaannya API, famili murni
API di referensi ini (1, 2, 3, 8, 13, 16) didalami oleh penggalian API
(detail API §4, status kandidat,
dibangun riset-dulu, status kandidat): rekon permukaan API
(mining spec/Postman/JS, penemuan GraphQL), inventaris bertanda
sumber + peta Producer→Consumer, matriks uji per peran, penggalian
per kelas (BOLA sistematis dari spec, cek normatif RFC 9700, GraphQL
dalam, race API finansial, SSRF baca-balik), tooling terverifikasi,
dan daftar jangan-lapor khas API. Standar bukti tetap yang di bawah
ini — penggalian itu merujuknya, bukan menggantikannya.

## Pola playbook lima bagian

Setiap famili di referensi ini dibaca dengan pola yang sama:
**1. Loop inti**(langkah uji), **2. Permukaan uji**(di mana
mencari), **3. Cek cepat**(uji penentu paling murah dulu),
**4. Sering terlewat**(yang luput dari penguji lain, plus
**Jebakan**false positive), **5. Routing berikutnya**(temuan
kelas ini dirangkai ke mana). **Bukti**menutup tiap famili:
standar bukti yang harus dipenuhi sebelum naik tingkat. Pola
diimplementasikan ulang dari Cybermes (Apache-2.0); isi tetap
milik kita.

## Standar bukti seragam (berlaku untuk semua famili, mengalahkan checklist)

- **Impacts in Scope dicek SEBELUM kandidat dinilai**(pelajaran
  G2-01): mekanisme tanpa baris impact yang membayar di tabel program
  adalah lead, bukan temuan — sekuat apa pun mekanismenya.
- **Hanya akun sendiri + data canary/dummy**(Batasan #2): loop
  dua-akun selalu memakai dua akun uji kita; objek "korban" adalah
  objek milik akun uji kedua kita — tidak pernah data pengguna asli.
  Sifat sekuensial/tertebaknya ID dibuktikan dari pasangan A/B dan
  struktur ID-nya, bukan dengan enumerasi massal atas record orang
  lain.
- **Disiplin manual bila program melarang otomasi**(preseden
  Basecamp: fase terautentikasi manual saja; scanning/brute-force
  otomatis = diskualifikasi). Teknik burst, fuzzing ID, dan batching
  hanya dijalankan bila aturan tertulis program mengizinkannya secara
  eksplisit; bila tidak, kelasnya dicatat sebagai lead berbasis
  baca-perilaku, bukan dieksekusi.
- **Gate 8 tetap berlaku**: tracker repo target (issue/PR/commit,
  buka + tutup) dicek sebelum validasi dinyatakan lolos, ditambah cek
  duplikat disclosed/hacktivity per root cause.
- **Bukti aftermath untuk temuan berbasis mutasi:**bila pemicunya
  non-GET/mutasi, bukti primer adalah **observasi akibatnya**lewat
  jalur baca normal — resource yang berubah dibaca ulang, batas
  otorisasi yang kini berperilaku beda dicek ulang, halaman tempat
  payload tersimpan ter-render — dengan langkah mutasinya
  didokumentasikan di reproduksi, bukan diulang demi membuktikan.
  Tanpa aftermath yang teramati, temuan tidak naik tingkat. Pola ini
  pasangan alami disiplin manual-only: mengulang mutasi lintas-akun
  justru langkah yang paling berisiko aturan. (Pola digabung
  dari AgntX-Hunter/BP5, pass 2 — pola saja.)
- **Bukti eksekusi untuk temuan sisi-klien (XSS DOM/tersimpan):**
  buktinya adalah eksekusi yang teramati di browser, bukan refleksi.
  Penanda dirancang **unik per pengujian**— cukup acak agar tak
  mungkin string bawaan halaman, cukup pendek agar tak terpotong
  sink — dan **terikat pada objek canary**yang memuatnya (halaman
  atau objek uji milik kita sendiri). Yang dihitung menyala: dialog
  atau hook tertangkap, atau penanda hadir di DOM *karena dijalankan*;
  penanda yang hanya terpantul sebagai teks tidak dihitung. Run
  kontrol wajib: input jinak pada titik injeksi yang sama tidak
  menyalakan penanda. Tanpa kontrol itu — atau bila hanya ada
  refleksi — kandidat tidak naik ke `poc_verified` (jalur sisi-klien,
  Validasi). (Pola dari Agentic-Bug-Hunter setelah
  inspeksi — pola saja; paketnya sendiri vonis jangan-instal.)
- Setiap kandidat keluar dari Uji dalam dengan tiga hal tertulis:
  **tingkat validasi**yang dituju (Validasi: `poc_verified` /
  `replay_stable` / PoC fork untuk Web3), **kelas kehilangan dana**
  (langsung / tidak langsung / tidak ada), dan **angka dampak
  terukur**— atau ia tetap lead.

## 1. BOLA / IDOR — kelas utama (preseden: prioritas P1 jalur Basecamp)

**Loop inti:**petakan semua pengenal objek (path, query, body, header,
cookie, argumen GraphQL) → isi akun uji B dengan objek yang bervariasi
dan catat semua ID-nya → putar ulang setiap request baca dan tulis
dengan sesi akun A memakai ID milik B → respons memuat data B = lolos →
ulangi tanpa token sama sekali → ulangi dengan metode HTTP lain pada
rute yang sama → uji referensi tak langsung: ekspor, tautan berbagi,
lampiran, draf/autosave, notifikasi, log audit, dan job terjadwal yang
memproses ID tanpa memeriksa ulang kepemilikan.

**Sering terlewat:**cek kepemilikan ada di resource induk tetapi
hilang di resource anak (nested); alias `me`/`current` yang dapat
ditukar dengan ID numerik; versi API lama/beta yang belum menerima
tambalan authZ versi baru; ID ter-encode (base64/hex) yang encoding-nya
diperlakukan sebagai pengaman; akhiran ekstensi (`.json`, `.xml`) yang
melewati middleware authZ; IDOR orde-dua — ID disimpan lalu diproses
async tanpa cek ulang; pengenal bersembunyi di header/cookie, bukan
hanya URL.

**Jebakan:**respons 200 berisi data kosong atau teredaksi berarti
authZ bekerja diam-diam — bukan temuan. Resource publik memang tanpa
otorisasi secara desain. Bila respons identik untuk ID apa pun, server
membaca dari konteks sesi dan parameter ID diabaikan.

**Bukti:**pasangan request A/B dan responsnya berdampingan; dampak
diukur dari objek akun uji B kita sendiri.

**Permukaan uji:**semua endpoint ber-ID objek: path, query, body, header, cookie, argumen GraphQL, ekspor/tautan berbagi/lampiran.

**Cek cepat:**satu request baca milik B diputar dengan sesi A; data B terbaca = lanjut, kosong/teredaksi = berhenti.

**Routing berikutnya:**temuan baca → uji tulis/hapus pada objek sama (famili ini), lalu mass assignment (2) dan otorisasi async (16) untuk orde-dua.
## 2. Mass assignment & field tersembunyi

**Loop inti:**tangkap request buat/ubah yang sah → kumpulkan nama
field kandidat dari respons endpoint lain, dokumentasi admin, skema
GraphQL, dan bundle JS → tambahkan field yang tidak ditawarkan UI:
peran, status verifikasi, paket/tier, kredit/saldo, pemilik/tenant,
flag keamanan (MFA, kunci akun) → baca ulang objek dari sesi bersih
untuk memastikan nilai benar-benar tersimpan di server → coba varian
bersarang, bentuk array, dan dua konvensi penamaan (camelCase dan
snake_case) → ulangi di endpoint registrasi (verifikasi otomatis dan
kredit awal adalah target klasiknya).

**Sering terlewat:**binding bersarang lolos dari allowlist yang hanya
memeriksa level atas; field kepemilikan yang memindahkan objek ke akun
lain (kelas ini berubah menjadi BOLA); sink auto-binding framework —
form/serializer tanpa daftar field eksplisit, model yang di-update
langsung dari body request.

**Jebakan:**field diterima di body tetapi diabaikan server (tidak ada
perubahan persisten) = bukan temuan; validasi skema yang membuang field
tak dikenal sebelum pemrosesan menutup kelas ini.

**Bukti:**nilai berubah secara persisten dan terbaca lintas sesi.

**Permukaan uji:**body buat/ubah profil, organisasi, langganan; field peran/flag/tier yang hanya tampil di UI admin.

**Cek cepat:**sisipkan satu field istimewa (`role`, `verified`, `tier`) ke request ubah yang sah; nilai persisten lintas sesi = lanjut.

**Routing berikutnya:**field peran lolos → transisi identitas (14); field saldo/harga lolos → logika bisnis (10) dan race (9).
## 3. JWT & kepercayaan token API

**Loop inti:**dekode header dan payload token milik kita sendiri →
catat `alg`, `kid`, `jku`/`x5u`, klaim peran/tenant, `iss`/`aud`, dan
`exp` → uji berurutan: `alg` diubah ke none; kebingungan algoritma
RS256→HS256 memakai kunci publik dari endpoint JWKS sebagai secret
HMAC; secret HMAC lemah diretas luring (hanya token kita sendiri);
`kid` diarahkan ke jalur file atau disuntik sebagai SQL; `jku`/`x5u`
menunjuk JWKS yang kita kendalikan; token kedaluwarsa atau tanpa `exp`
tetap diterima; klaim peran/tenant diubah setelah penempaan berhasil.

**Sering terlewat:**token mobile dipakai ulang di permukaan web dan
sebaliknya; `iss`/`aud` tidak dicocokkan antar-klien; token disimpan di
localStorage (rantai ke XSS); kunci yang di-pin di kode membuat
serangan `jku` mati — catat sebagai false positive, bukan kegagalan uji.

**Bukti:**token tempaan diterima endpoint in-scope dan memberi akses
yang tidak dimiliki token asli; simpan token asli vs tempaan dan
respons keduanya.

**Permukaan uji:**semua endpoint menerima JWT/token API; permukaan mobile vs web; endpoint refresh.

**Cek cepat:**dekode token sendiri, ubah satu klaim, kirim ke endpoint in-scope; diterima = lanjut.

**Routing berikutnya:**token tempaan diterima → BOLA (1) dengan identitas baru; refresh longgar → sesi (7).
## 4. OAuth / OIDC

**Loop inti:**petakan alur penuh — authorize, callback, tukar token,
logout → putar ulang callback dengan `state`/`nonce` diubah, dihapus,
atau statis → uji validasi `redirect_uri`: pencocokan awalan longgar,
rantai open-redirect, sisa localhost, kebingungan path → PKCE: klien
publik tanpa PKCE, verifier tidak ditegakkan, alur diturunkan →
`aud`/`iss` longgar dan pemakaian ulang token lintas-klien →
pengikatan akun: apakah callback bisa mengikat identitas provider
penyerang ke sesi korban (login CSRF) → bandingkan klien SPA, mobile,
dan web; validasi terlemah biasanya hidup di salah satunya.

**Sering terlewat:**scope yang diterbitkan lebih luas dari yang
diminta klien; satu akun provider bisa di-rebind ke akun lokal lain;
`nonce` tidak divalidasi saat ID token kembali.

**Bukti:**alur selesai ujung-ke-ujung di akun uji kita dengan ikatan
identitas yang salah.

**Permukaan uji:**authorize, callback/redirect_uri, tukar code, linking akun, scope yang diterbitkan.

**Cek cepat:**satu putaran alur penuh di akun uji; periksa ikatan code↔klien dan redirect yang longgar.

**Routing berikutnya:**redirect longgar → rantai pencurian code; scope berlebih → BOLA (1) via token hasil.
## 5. SAML / SSO

**Loop inti:**tangkap satu putaran login utuh → tandai node XML mana
yang ditandatangani dan atribut apa yang menggerakkan pengikatan akun
(NameID, email) → uji: assertion tanpa tanda tangan diterima;
signature wrapping (assertion jahat diselipkan di samping yang sah);
validasi Audience/Recipient/Destination longgar; replay — `InResponseTo`
tidak diperiksa, jendela `NotBefore`/`NotOnOrAfter` longgar; pemetaan
akun hanya dari email atau dengan pelipatan huruf besar-kecil →
bandingkan alur SP-initiated dan IdP-initiated → perilaku parser XML di
sekitar dokumen SAML.

**Sering terlewat:**kebingungan issuer pada deployment multi-tenant;
atribut tak terverifikasi dari IdP diterima sebagai identitas.

**Bukti:**login sebagai akun uji B memakai assertion yang dimanipulasi
dari sesi A.

**Permukaan uji:**ACS endpoint, assertion XML, deployment multi-tenant, metadata IdP.

**Cek cepat:**satu login utuh ditangkap; tandai node yang benar-benar diverifikasi server.

**Routing berikutnya:**login sebagai B berhasil → sesi (7) dan transisi identitas (14).
## 6. Reset & perubahan kata sandi

**Loop inti:**minta beberapa token reset untuk akun kita dan analisis
polanya (sekuensial, turunan waktu, turunan email) → uji umur token:
dipakai ulang setelah sukses, dipakai setelah jendela wajar berlalu →
endpoint ubah sandi: parameter akun ditukar ke akun uji lain; field
sandi-lama dihilangkan atau diisi salah; CSRF pada form reset/ubah →
alur multi-langkah: lompat langkah, putar ulang token konfirmasi
terhadap akun lain → periksa apakah reset menampilkan sandi lama
(indikasi penyimpanan reversibel).

**Sering terlewat:**kode reset dikembalikan oleh endpoint API
terpisah tanpa pengiriman email; perlindungan CSRF hanya ada di POST
dan absen di GET; status akun target disimpan di sesi antar-langkah
sehingga bisa dialihkan di tengah alur.

**Jebakan:**token yang terlihat pendek/numerik bisa membawa suffix
HMAC yang tidak tampak di fragmen URL — nilai seluruh token yang
divalidasi server, bukan tampilannya; sandi sementara yang dibuat baru
saat reset bukan bukti penyimpanan reversibel.

**Bukti:**pengambilalihan penuh akun uji B dari sesi A, atau token
terprediksi yang berhasil direkonstruksi — bukan sekadar kesan pola.

**Permukaan uji:**minta token, verifikasi kode, set kata sandi baru; kanal email/SMS/API.

**Cek cepat:**minta beberapa token untuk akun sendiri; analisis entropi, umur, dan pemakaian ulang.

**Routing berikutnya:**pengambilalihan B → sesi (7): apakah sesi lama B ikut mati?.
## 7. Sesi: fiksasi & siklus hidup

**Loop inti:**catat token pra-login → login dengan token itu utuh →
apakah token lama tetap berlaku pasca-login (fiksasi) → logout: sesi
mati di server atau hanya cookie yang dibersihkan klien → ubah sandi
atau email: apakah semua sesi lain ikut mati → atribut cookie
(Secure, HttpOnly, SameSite, awalan `__Host-`), ID sesi muncul di URL,
token terkirim lewat HTTP → token "remember me": acak? sekali pakai
dan berotasi tiap pemakaian? bisa dicabut? mati saat logout dan ubah
sandi? → entropi ID sesi dari sampel token kita sendiri.

**Sering terlewat:**rotasi lunak — ID baru diterbitkan tetapi yang
lama tetap sah; token auth stateless yang bisa dipulihkan setelah
logout; sesi paralel tanpa batas dan tanpa daftar/cabut sesi.

**Jebakan:**`Set-Cookie` pasca-login dengan nilai sama bisa berarti
perpanjangan masa berlaku, bukan rotasi — hanya nilai yang berbeda
membuktikan rotasi; token stateless (JWT) dinilai dari expiry dan
revocation-nya, bukan dari fiksasi.

**Bukti:**token pra-login atau pasca-logout yang masih membuka sesi
terauntentikasi akun uji kita.

**Permukaan uji:**login, logout, ganti kata sandi, step-up, token pra-login.

**Cek cepat:**login dengan token pra-login utuh; token sama sesudah login = fiksasi, lanjut.

**Routing berikutnya:**sesi bertahan → transisi identitas (14); token bocor di URL → cache (15).

## Inti famili 1–7 — cek cepat


Tiap famili: loop inti, permukaan, cek cepat, sering terlewat +
jebakan, routing, bukti (detail famili). Inti:

1. **BOLA/IDOR (utama).**Semua pengenal objek (path/query/body/
   header/cookie/GraphQL); ID B dengan sesi A, tanpa token, metode
   lain, referensi tak langsung (ekspor/share/lampiran/draf/notifikasi/
   log/job). 200 kosong/teredaksi = authZ bekerja; respons identik ID
   apa pun = ID diabaikan. → tulis/hapus, 2, 16.
2. **Mass assignment.**Field tak ditawarkan UI (peran, verifikasi,
   tier, saldo, pemilik, flag MFA) ke buat/ubah/registrasi,
   bersarang/array/camel+snake; baca ulang lintas sesi. Tak persisten
   = bukan temuan. → 14, 10, 9.
3. **JWT/token.**Dekode token sendiri; none, RS256→HS256 kunci
   publik JWKS, secret lemah, `kid` traversal/SQL, `jku` JWKS kita,
   kedaluwarsa. Bukti token tempaan diterima memberi akses baru.
4. **OAuth/OIDC.**authorize→callback→tukar→logout; `state`/`nonce`,
   `redirect_uri` longgar, PKCE turun, `aud`/`iss`, lintas-klien,
   login CSRF/linking; bandingkan SPA/mobile/web.
5. **SAML/SSO.**Assertion tanpa tanda tangan, wrapping,
   Audience/Recipient/Destination, replay, pemetaan email saja;
   SP- vs IdP-initiated, multi-tenant.
6. **Reset/ubah sandi.**Pola/umur/pakai-ulang token, tukar parameter
   akun, sandi-lama hilang/salah, CSRF, lompat langkah, kode via API.
   Bukti ambil alih B / token terekonstruksi, bukan kesan pola.
7. **Sesi.**Fiksasi pra-login, logout server vs cookie, ubah
   sandi/email bunuh sesi lain?, cookie/ID URL/HTTP, remember-me
   rotasi/cabut. Rotasi hanya nilai berbeda.
