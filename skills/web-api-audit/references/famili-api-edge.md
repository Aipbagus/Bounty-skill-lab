# Detail Famili 8–18, Modul Kondisional & Rangkai Antar-Famili

GraphQL, race, logika bisnis, smuggling, SSRF, paritas, transisi identitas, cache, asinkron, kepercayaan browser, eksposur aset, modul kondisional (SSTI, prototype pollution, templat injeksi canary, NoSQL, challenge web, konektor AI), penutup rangkai, dan rujukan ronde 2.

---

## 8. GraphQL: introspeksi, resolver, parameter tersembunyi

**Loop inti:**temukan endpoint → introspeksi (bila dimatikan,
rekonstruksi skema dari saran error dan bundle JS/mobile) →
inventarisasi query/mutation yang menerima argumen ID → uji kepemilikan
per resolver dengan pasangan A/B — otorisasi sering hidup di middleware
REST dan tidak pernah turun ke resolver → mutation lintas-akun (ubah
email adalah rantai ambil-alih klasik) → interface node Relay: ID
global ter-encode dibuka, disusun ulang, diuji → field tersembunyi di
definisi tipe dan tipe input (field admin, filter internal, flag
fitur) → batching/alias sebagai pengali (hanya bila aturan program
mengizinkan otomasi).

**Sering terlewat:**resolver tanpa autentikasi sama sekali; oracle
eksistensi dari perbedaan pesan "tidak ditemukan" vs "dilarang";
query persisten tersimpan yang melewati authZ; permukaan GraphQL
sebagai stack kedua di samping REST dengan middleware berbeda.

**Jebakan:**skema terekspos tetapi semua resolver menegakkan
kepemilikan — introspeksi saja, tanpa resolver yang lolos, adalah lead.

**Bukti:**tetap pasangan A/B per resolver, dengan skema sebagai peta,
bukan sebagai temuan.

**Permukaan uji:**endpoint GraphQL, introspeksi, resolver per field, batching/alias.

**Cek cepat:**introspeksi atau rekonstruksi skema; satu resolver ber-ID diuji pasangan A/B.

**Routing berikutnya:**resolver bocor → BOLA (1) sistematis via §4.1 di `references/api-otorisasi-auth.md`; batching → race (9).
## 9. Race condition / TOCTOU

**Loop inti:**cari operasi satu-kali dan mirip-saldo: klaim/redeem
kupon atau bonus, transfer dan penarikan, reservasi stok, verifikasi
token/email, fungsi berbatas pakai → tangkap request pengubah state →
kirim N salinan sedekat mungkin secara bersamaan (grup paralel,
gerbang rilis bersama, atau burst HTTP/2 satu-paket) → klasifikasi
hasil: sukses ganda, baris ledger ganda, atau saldo akhir tak
konsisten → kirim N salinan yang sama secara sekuensial sebagai
kontrol.

**Prasyarat kita:**burst paralel adalah otomasi — jalankan hanya bila
aturan tertulis program mengizinkannya. Di jalur manual-only
(Basecamp), kelas ini dicatat sebagai lead dari baca-perilaku/baca-kode,
bukan dieksekusi.

**Sering terlewat:**target verifikasi (email, tautan, linking OAuth)
bernilai setara target saldo; jendela antar-langkah pada alur
buat→bayar→konfirmasi yang tidak terikat kriptografis; batas laju yang
dicek-lalu-ditambah secara tak atomik sehingga burst paralel melewati
cap yang tidak pernah tercapai secara sekuensial.

**Bukti:**artefak server-side yang dapat direproduksi (dua baris, dua
grant, saldo salah) dengan penanda unik per salinan untuk korelasi —
bukan satu retry yang kebetulan lolos.

**Permukaan uji:**klaim/redeem satu-kali, saldo, kupon, kuota, verifikasi tautan.

**Cek cepat:**dua request paralel identik pada operasi satu-kali (bila otomasi diizinkan program).

**Routing berikutnya:**selisih terukur → logika bisnis (10); artefak ganda → bukti Validasi.
## 10. Logika bisnis & alur kerja

**Loop inti:**petakan alur multi-langkah dan titik serah data
antar-komponen → kirim nilai logis tak valid (kuantitas negatif, harga
di luar rentang, ID tak ada) dan periksa penolakan server, bukan hanya
validasi klien → bandingkan field tersembunyi (harga, diskon, peran)
dengan tampilan GUI lalu ubah → lompat langkah: navigasi langsung ke
langkah akhir, dan periksa manfaat parsial dari alur yang ditinggalkan
di tengah → uji batas pakai fungsi satu-kali lewat navigasi mundur/maju
dan panggilan API berulang → parameter tertebak yang membuka fitur
tersembunyi (flag debug/admin).

**Sering terlewat:**state alur disimpan di URL, cookie, atau
localStorage sehingga bisa diutak-atik klien; jendela konsistensi
eventual antar-layanan sebagai ruang double-spend; endpoint log audit
yang bisa diakses atau diubah pengguna biasa.

**Bukti:**keuntungan terukur di akun uji kita (selisih harga, fitur
berbayar aktif tanpa bayar) dengan langkah bernomor.

**Worksheet invarian async & finansial:**untuk
alur uang dan entitlement, tulis invariannya sebelum menguji:
quote → checkout → fulfillment → refund harus terikat pada jumlah,
mata uang, dan pemilik yang sama di setiap langkah; manfaat satu-kali
(kredit, kupon, trial) terikat pada identitas yang membayar, bukan
pada sesi yang menebus; kunci idempotensi dimiliki pihak yang berhak,
bukan siapa pun yang mengulang request; dan hanya event terverifikasi
(pembayaran terkonfirmasi, bukan callback mentah) yang boleh
mengotorisasi fulfillment. Uji setiap invarian di titik serahnya —
termasuk hasil yang tiba tertunda (job, webhook, antrean) setelah
status akun berubah di tengah alur; pasangan alur ini dengan famili
16 untuk sisi pengantarannya.

**Permukaan uji:**alur multi-langkah, harga/diskon, persetujuan, state di klien.

**Cek cepat:**satu langkah alur dilompati/diurut ulang; keuntungan terukur di akun uji = lanjut.

**Routing berikutnya:**keuntungan finansial → race (9); state klien → mass assignment (2).
## 11. HTTP request smuggling

**Loop inti:**identifikasi rantai front-end (CDN/proxy/load balancer)
dan back-end → probe desinkronisasi CL.TE, TE.CL, dan TE.TE lewat
perbedaan timing dan respons → varian obfuskasi header
Transfer-Encoding (duplikat, spasi/tab, kapitalisasi, lipatan baris) →
konfirmasi dengan poison awalan jinak yang mengubah interpretasi
request berikutnya pada sesi kita sendiri → eskalasi yang mungkin:
bypass kontrol akses front-end, peracunan cache, penangkapan request
berikutnya.

**Batasan kita:**konfirmasi desinkronisasi berhenti begitu terbukti
dengan penanda jinak; menangkap request/sesi pengguna lain yang
mengantre bukan bukti yang kita kumpulkan (Batasan #2).

**Jebakan:**selisih timing dari latensi jaringan; back-end heterogen
di belakang load balancer menghasilkan variasi tanpa desinkronisasi;
respons 400 dari WAF sebelum pasangan server yang rentan.

**Bukti:**perbedaan interpretasi yang dapat direproduksi antara
front-end dan back-end, ditunjukkan pada request kita sendiri.

**Varian HTTP/2:**bila rantai memakai HTTP/2
di tepi dan HTTP/1.1 di belakang, tambahkan terjemahan h2→h1 ke loop:
pseudo-header dan header terlarang yang diterjemahkan longgar,
panjang konten yang tidak konsisten antar-versi protokol, dan
normalisasi nama header yang berbeda antar-perantara. Prasyaratnya
sinyal arsitektur (dua perantara yang terbukti menafsirkan request
yang sama secara berbeda) — tanpa sinyal itu varian ini tidak dibuka.

**Permukaan uji:**rantai CDN/proxy/load balancer di depan origin; header ganda/obs-fold.

**Cek cepat:**perbedaan interpretasi panjang request teramati tanpa meracuni antrean bersama.

**Routing berikutnya:**desinkronisasi terbukti → berhenti di bukti; jangan eksploitasi antrean pengguna lain.
## 12. SSRF

**Loop inti:**inventarisasi parameter URL/host dan fitur fetch:
pratinjau tautan, webhook, impor file/feed, generator PDF/HTML →
callback out-of-band milik kita untuk SSRF buta → target internal dari
posisi server: loopback, panel admin localhost, metadata cloud
(169.254.169.254, metadata.google.internal), skema file → bila
disaring: representasi IP alternatif (desimal, oktal, heksadesimal,
bentuk pendek), userinfo dan fragmen untuk kebingungan parser, rantai
redirect dari URL yang diizinkan, DNS rebinding → pada generator PDF,
tag img/iframe/script di konten kita adalah permukaan fetch-nya.

**Sering terlewat:**fetch terjadi di worker async sehingga respons
tidak mencerminkan hasil — hanya callback out-of-band yang
membuktikan; allowlist memvalidasi URL sebelum redirect tetapi tidak
memeriksa tujuan akhirnya.

**Bukti:**callback out-of-band dari infrastruktur target ditambah
satu respons internal yang terukur; fetch ke URL eksternal saja, tanpa
jangkauan internal, adalah lead.

**Permukaan uji:**parameter URL/host, fitur fetch/impor/webhook, renderer PDF/gambar.

**Cek cepat:**callback out-of-band dari infrastruktur target ke penanda kita.

**Routing berikutnya:**fetch internal terbaca → eksposur aset (18); hanya DNS callback = lead, bukan temuan.
## 13. Paritas lintas klien & versi API

**Loop inti:**normalkan operasi menurut aksi bisnisnya (operasi
kanonis: "ekspor workspace", "ubah peran anggota"), bukan menurut
URL → petakan setiap operasi kanonis ke semua rutenya: web saat ini,
klien mobile, klien desktop, dan versi API lama/beta yang masih
diterima server → jalankan matriks authZ pada setiap rute dengan akun,
objek, dan state yang sama → buat matriksnya temporal dengan kolom:
klien/build, versi API, tenant, status identitas/entitlement,
transisi terakhir, sinkron atau tertunda, keputusan yang diharapkan,
keputusan yang teramati → ikuti satu operasi sensitif ujung-ke-ujung
(permintaan → pembuatan job → penerbitan unduhan → sesudah keanggotaan
dicabut) dan catat di titik mana keputusan server berubah.

**Sering terlewat:**versi lama/beta yang belum menerima tambalan
authZ versi baru (pasangan alami famili 1); pemfilteran field yang
berbeda per klien — klien mobile menerima field yang disembunyikan
web; step-up (MFA, konfirmasi sandi) yang hanya ditegakkan klien web;
token yang diterbitkan untuk satu klien diterima klien lain tanpa cek
audience (akarnya di famili 3, buktinya di sini); operasi yang
disembunyikan UI tetapi diterima API.

**Jebakan:**perbedaan presentasi UI bukan perbedaan kontrol server —
yang dihitung keputusan server, bukan tampilannya. Respons yang
teredaksi berbeda per klien bisa jadi desain yang terdokumentasi;
cek dokumentasi program sebelum menilai.

**Bukti:**pasangan request lintas klien/rute pada akun, objek, dan
state yang identik, dengan selisih keputusan terlokalisasi persis
(UI, penerimaan API, atau eksekusi hilir) — bukan sekadar "endpoint
lama masih hidup".

**Permukaan uji:**versi API lama/beta, klien mobile vs web, endpoint legacy.

**Cek cepat:**operasi sama di versi lama dengan sesi A atas objek B.

**Routing berikutnya:**versi lama longgar → famili kelas aslinya (1/2/3) di versi itu.
## 14. Transisi identitas & step-up

**Loop inti:**susun ledger transisi identitas sebelum menguji: untuk
setiap transisi — pendaftaran MFA, penggantian/penghapusan faktor,
reset sandi, perubahan email, taut-lepas SSO, undang/hapus anggota
organisasi, offboarding — catat bukti identitas yang dituntut,
kesegaran autentikasi yang disyaratkan (apakah step-up diminta),
sesi dan token yang bertahan sesudahnya, notifikasi yang terkirim,
dan jendela pemulihannya → uji setiap baris ledger dengan sesi akun
uji kita sendiri dari konteks kedua (browser/perangkat lain):
transisi dijalankan, lalu sesi lama dicoba lagi pada operasi sensitif.

**Sering terlewat:**sesi dan token refresh yang tetap hidup setelah
sandi atau faktor diganti; token anggota yang tidak dicabut saat
offboarding organisasi; penautan SSO yang mencocokkan berdasar email
tanpa verifikasi kepemilikan (jalur pengambilalihan akun); penghapusan
faktor terakhir tanpa step-up; perangkat tepercaya yang tidak bisa
dicabut dari daftar; perubahan email yang tidak membatalkan tautan
pemulihan lama. Famili ini merangkai famili 4, 5, 6, dan 7 — bedanya
objek ujinya transisi antar-status, bukan mekanisme tunggalnya.

**Jebakan:**kelonggaran yang tertulis sebagai desain (sesi bertahan
by design disertai notifikasi dan daftar sesi yang bisa dicabut)
bukan temuan; bedakan kebijakan tertulis program dari perilaku yang
menyimpang darinya.

**Bukti:**ledger terisi penuh plus satu transisi yang melanggar
invarian tertulisnya sendiri, dibuktikan dengan sesi akun uji —
sesudah transisi X, sesi/token Y yang seharusnya mati masih
mengotorisasi operasi Z.

**Permukaan uji:**ledger transisi: daftar, verifikasi, naik peran, turun peran, hapus akun.

**Cek cepat:**satu transisi dijalankan; periksa sesi/token lama sesudahnya.

**Routing berikutnya:**sesi lama hidup → sesi (7); peran naik tanpa step-up → mass assignment (2).
## 15. Cache bersama: poisoning & deception

**Loop inti:**identifikasi respons personal yang melewati cache
bersama (CDN/gateway): halaman akun, redirect login, unduhan,
respons API bertanda cache → petakan dimensi kunci cache (host, path,
query, cookie, header) terhadap konteks yang mengubah respons (akun,
tenant, bahasa, wilayah) → poisoning: sisipkan penanda jinak lewat
input yang mungkin tidak masuk kunci (header tak ter-key, varian
host) pada path milik kita dan periksa apakah respons bersama berubah
untuk konteks lain → deception: periksa apakah konten privat
diperlakukan bisa-di-cache (mis. akhiran statis semu di belakang URL
privat) lalu baca dari konteks anonim akun uji kita sendiri.

**Sering terlewat:**header tak ter-key yang terpantul ke redirect
atau URL absolut di badan respons; respons error yang ter-cache dan
menyebar; cache di gateway API untuk endpoint berautentikasi;
kunci cache yang mengabaikan varian tenant pada host multi-tenant.

**Jebakan:**cache yang ter-key benar pada cookie sesi bekerja
sebagaimana mestinya — bukan temuan. Poisoning yang hanya memengaruhi
request kita sendiri tidak membuktikan penyimpanan bersama. Header
`Cache-Control: private` yang dihormati CDN menutup kelas ini.

**Bukti:**respons ter-cache yang memuat penanda atau data akun uji A
terbaca dari konteks anonim/akun uji B, disertai header cache
(`Age`, penanda hit penyedia) sebagai bukti penyimpanan bersama.

**Permukaan uji:**respons personal lewat CDN/cache bersama; header tak ter-key.

**Cek cepat:**respons akun A diminta ulang tanpa sesi; penanda A muncul = lanjut.

**Routing berikutnya:**data ter-cache → BOLA (1) via cache; header terpantul → kepercayaan browser (17).
## 16. Otorisasi asinkron & koneksi persisten

**Loop inti:**petakan kanal persisten (WebSocket, SSE) dan pekerjaan
tertunda (job, ekspor, antrean unduhan, webhook keluar) → pisahkan
tiga keputusan yang sering dicampur: autentikasi koneksi, otorisasi
per-kanal/per-event, dan nasib pekerjaan setelah pencabutan → uji
langganan sesi akun A ke kanal objek/tenant akun B → uji pencabutan:
cabut keanggotaan/token di tengah koneksi atau sesudah job dibuat,
lalu amati apakah event dan hasil tetap terkirim → uji reconnect
dengan token kedaluwarsa atau yang sudah dicabut.

**Sering terlewat:**otorisasi hanya diperiksa saat handshake, tidak
pernah per pesan; hasil ekspor yang bisa diunduh siapa pun pemegang
tautannya tanpa batas waktu; job yang dibuat sebelum offboarding
tetap mengantar hasil sesudahnya; event broadcast yang memuat data
tenant lain ke semua pendengar.

**Jebakan:**kanal publik memang broadcast menurut desain. Tautan
unduhan bertanda tangan dengan masa berlaku pendek adalah kontrol
yang bekerja. Tampilan lokal yang basi di klien bukan pengantaran
baru dari server — bedakan keduanya dari stempel waktu server.

**Bukti:**event atau hasil milik akun uji B diterima sesi A, atau
tetap terkirim sesudah pencabutan, dengan rangkaian stempel waktu
pembuatan → transisi → penerimaan.

**Permukaan uji:**WebSocket, SSE, job async, webhook keluar, antrean.

**Cek cepat:**event milik B diterima sesi A, atau job memproses ID tanpa cek ulang.

**Routing berikutnya:**orde-dua terbukti → BOLA (1); handshake saja dicek → sesi (7).
## 17. Kepercayaan browser: CORS, postMessage, embedding

**Loop inti:**untuk endpoint berkredensial, uji refleksi `Origin`:
origin asing kita, `null`, subdomain liar, dan skema tak lazim,
selalu dibaca bersama `Access-Control-Allow-Credentials` dan
sensitivitas responsnya → inventarisasi handler `postMessage` dari
bundle JS (disiplin file-per-file Uji dalam): periksa validasi origin
pengirim di penerima dan `targetOrigin` di pengirim, terutama pada
iframe tertanam dan jendela pembayaran/SSO → embedding: periksa
`frame-ancestors`/X-Frame-Options hanya untuk aksi pengubah state
yang benar-benar bisa didorong lewat klik tertanam.

**Sering terlewat:**CORS longgar yang hanya hidup di subdomain API
lama; handler postMessage di komponen pihak ketiga tertanam yang
mewarisi kepercayaan halaman induk; kebijakan cookie yang membuat
konfigurasi tampak aman di atas kertas tetapi kredensial tetap ikut
pada subrequest tertentu.

**Jebakan:**header permisif tanpa kredensial dan tanpa data sensitif
bukan temuan — konfigurasi buruk bukan dampak. Handler postMessage
yang tidak menyentuh data atau aksi sensitif adalah lead. Clickjacking
pada halaman baca-saja tidak naik tingkat.

**Bukti:**halaman dari origin kita membaca respons berkredensial
berisi data akun uji, atau pesan kita diterima handler dan memicu
aksi/perubahan teramati pada objek canary kita.

**Permukaan uji:**endpoint berkredensial, refleksi Origin, postMessage, embedding iframe.

**Cek cepat:**halaman origin kita membaca respons berkredensial target.

**Routing berikutnya:**CORS lolos → pencurian data via browser korban; postMessage longgar → XSS rantai.
## 18. Eksposur aset eksternal & provenance rilis

**Loop inti:**hanya untuk aset yang tertulis in-scope: inventarisasi
dari sumber yang diizinkan — storage/bucket publik yang tertaut dari
aset in-scope, subdomain menggantung (CNAME menunjuk layanan yang
tidak lagi terdaftar), output CI dan artefak publik, file terekspos
(konfigurasi, backup, source map) → bedakan materi publik yang memang
disengaja dari data privat → untuk source map dan konfigurasi, uji
apakah secret di dalamnya masih aktif pada aset in-scope (tanpa
memakai secret itu ke sistem lain) → untuk subdomain menggantung,
takeover hanya dibuktikan bila aturan program mengizinkannya, dengan
halaman penanda jinak milik kita, dan tanpa menyentuh data pengguna
asli.

**Sering terlewat:**bucket artefak rilis yang bisa ditulisi (rantai
kepercayaan update — pasangan modul supply-chain di `../../hunt-methodology/SKILL.md` skill hunt);
source map produksi yang memuat endpoint internal; subdomain staging
yang mewarisi kepercayaan SSO domain utama.

**Jebakan:**bucket publik yang memang CDN aset statis bukan temuan.
Secret yang sudah mati/tercabut bukan temuan. DNS menggantung tanpa
takeover terverifikasi adalah lead, bukan temuan — dan takeover di
luar scope tertulis program tidak dilakukan.

**Bukti:**satu artefak privat terukur yang terbaca (isi diredaksi
dalam laporan), atau takeover yang dibuktikan halaman penanda kita
sendiri.

**Permukaan uji:**bucket, artefak rilis, subdomain yatim, sourcemap, CI/CD publik.

**Cek cepat:**satu artefak privat terukur terbaca (isi diredaksi di bukti).

**Routing berikutnya:**artefak rilis bisa ditulisi → rantai supply-chain; secret terbaca → buktikan aksesnya dulu.
## Modul kondisional — terpicu arsitektur, bukan famili rutin

Dibuka hanya bila sinyal arsitektur ada (stack, dependensi, perilaku
error); tanpa sinyal, modul ini tidak menghabiskan time-box.

- **SSTI:**logika deteksi berkanal — bedakan kanal observasi
  (ter-render, berbasis error, boolean, waktu, out-of-band, polyglot)
  → polyglot universal untuk deteksi → identifikasi engine dari
  fingerprint pesan error → eskalasi hanya sesudah engine pasti.
  Disiplin kontrol PayloadsAllTheThings berlaku: uji boolean memakai
  pasangan payload kontrol ok/error, minimal dua pasang, untuk
  menghindari false positive.
- **Prototype pollution:**rantai sumber → sink wajib lengkap:
  sumber (parser query/body, merge objek dalam) dan gadget yang
  terjangkau di dependensi yang benar-benar terpasang. Tanpa gadget
  terjangkau, hasilnya lead.
- **Templat injeksi canary (lab s.d. ):**SQLi boolean/time/second-order, NoSQL/LDAP, command/argument, SSTI, XSS per konteks, XXE, header/CRLF/host, GraphQL argument/batch, JSON parser differential. Input canary sendiri, kontrol negatif berpasangan, berhenti pada bukti evaluasi pertama; error parser saja bukan temuan, jangan ekstrak data pihak ketiga.
- **Injeksi NoSQL:**operator injeksi pada parameter login/pencarian;
  bukti adalah bypass atau kebocoran terukur pada akun uji — error
  parser saja bukan temuan.
- **Challenge web (CAPTCHA/Turnstile/bot-wall) dalam alur berizin:**
  challenge yang muncul di tengah alur yang memang berizin ditangani
  sebagai batas integrasi, bukan diakali. Polanya: request/result
  bertipe (jenis challenge, URL, sitekey, action, timeout); target
  hanya dari allowlist scope dengan penjaga SSRF (skema http/https
  saja, tolak loopback/privat/link-local/metadata); routing
  local-first (browser/sidecar milik sendiri dulu, provider
  terkonfigurasi eksplisit terakhir, lalu berhenti); validasi
  semantik — HTTP 200 bukan sukses kecuali hasil menyatakan solved;
  token/cookie/kunci diredaksi rekursif dan tidak pernah masuk log,
  hasil sensitif hanya di memori untuk alur itu; fail-closed —
  kegagalan provider tetap kegagalan, tidak ada token karangan.
  Batasnya: hanya scope berizin; browser Muse menangani CAPTCHA
  pada tugas web; situs memblokir agen berarti berhenti, cari jalur
  resmi lain, atau tawarkan ambil-alih manual — jangan memutar
  melewati rate-limit/bot-wall di luar penanganan challenge browser
  itu sendiri; tidak ada credential stuffing atau pembuatan akun
  massal; kunci provider berbayar adalah keputusan biaya operator dan
  tidak pernah dimasukkan tanpa perintahnya. Toolkit referensi pola
  ini: UcelX/captcha-solver (MIT) — lapisan integrasi saja, tanpa
  backend/kunci; penyelesaian live butuh provider milik sendiri.
- **Konektor AI & aksi terdelegasi:**untuk fitur AI di dalam aplikasi
  web, modul LLM di `../../hunt-methodology/SKILL.md` skill hunt yang memimpin; tambahan di sini adalah
  batas konektornya: izin dokumen/repositori yang ditarik atas nama
  pengguna, dan persetujuan manusia sebelum aksi berdampak — data atau
  kewenangan yang menyeberangi batas tenant adalah temuan, pengaruh
  prompt semata adalah lead.

## Penutup: rangkai antar-famili

Sesuai Validasi, temuan kecil Web2 dirangkai sebelum dinilai: reset
sandi membuka sesi, BOLA membuka logika bisnis, SSRF membuka permukaan
internal, smuggling membuka bypass front-end. Satu bypass yang berlaku
di seluruh permukaan yang sudah dipetakan bernilai jauh di atas
instans pertamanya — tetapi setiap instans tetap dibuktikan dengan
standar bukti di atas, bukan diasumsikan.

Rangkaian lintas permukaan: temuan dari jalur aplikasi (../../app-audit/SKILL.md)
— endpoint yang hanya terlihat di aplikasi, token yang berlaku lintas
klien, hasil job yang hidup lebih lama dari status keanggotaan —
kembali ke famili 13 dan 16 di berkas ini; sebaliknya
selisih paritas yang ditemukan di sini menjadi hipotesis pertama yang
diperiksa di register komponen aplikasi.

## Rujukan metode ronde 2

Honeypot defensif dan kontrol negatif berpasangan ,
account-flow awal/akhir siklus (pre-ATO, verifikasi,
undangan, registrasi, reset, 2FA, invalidasi sesi, OAuth, hapus
akun), dan matriks+transisi BOLA  dieksekusi sebagai
oracle canary di lab; vonis hanya sah bila kunci serangan terpenuhi
dan kontrol negatif bersih.

## Inti famili 8–18 — cek cepat

8. **GraphQL.**Introspeksi/rekonstruksi saran error/bundle; A/B per
   resolver + mutation, node Relay, field tersembunyi, batching bila
   diizinkan. Introspeksi saja = lead.
9. **Race/TOCTOU.**Satu-kali/mirip-saldo, N bersamaan hanya bila
   otomasi diizinkan, kontrol sekuensial; bukti artefak reproduksibel
   (dua grant/saldo salah), penanda unik.
10. **Logika bisnis.**Nilai tak valid, field tersembunyi vs GUI,
    lompat langkah, batas satu-kali, flag tertebak. Worksheet
    invarian: quote→checkout→fulfillment→refund terikat
    jumlah/mata uang/pemilik; manfaat satu-kali terikat pembayar;
    idempotensi milik yang berhak; hanya event terverifikasi
    mengotorisasi — termasuk hasil tertunda (pasangan 16).
11. **Smuggling.**CL.TE/TE.CL/TE.TE + obfuskasi, poison jinak sesi
    sendiri; h2→h1 hanya bila dua perantara terbukti beda tafsir.
    Berhenti terbukti, jangan tangkap request orang lain.
12. **SSRF.**Parameter URL/fitur fetch, callback kita, loopback/
    metadata/file, IP alternatif/userinfo/redirect/rebinding. Bukti
    callback + respons internal; fetch eksternal saja = lead.
13. **Paritas klien/versi.**Operasi kanonis ke web/mobile/desktop/
    versi lama, matriks akun/objek/state sama + kolom temporal, ikuti
    sampai sesudah pencabutan. Beda UI ≠ beda kontrol server.
14. **Transisi identitas/step-up.**Ledger tiap transisi (MFA, reset,
    email, SSO, anggota, offboarding): bukti, kesegaran, sesi/token
    bertahan, notifikasi, pemulihan; uji konteks kedua. Desain
    tertulis longgar bukan temuan.
15. **Cache bersama.**Kunci cache vs akun/tenant/bahasa; poisoning
    header tak ter-key path kita, deception akhiran statis URL privat
    dibaca anonim; bukti penanda A di konteks lain + `Age`/hit.
16. **Asinkron/persisten.**Pisahkan auth koneksi, otorisasi
    per-kanal/event, nasib job sesudah pencabutan; langganan A ke B,
    cabut tengah koneksi, reconnect token mati.
17. **Kepercayaan browser.**Refleksi Origin + kredensial +
    sensitivitas; `postMessage` origin/`targetOrigin`; embedding
    hanya aksi ubah-state. Header permisif tanpa data bukan temuan.
18. **Aset eksternal/provenance.**Hanya in-scope: bucket tertaut,
    subdomain menggantung, CI/artefak, config/backup/source map;
    secret masih aktif (tanpa pakai ke sistem lain); takeover hanya
    bila diizinkan. CDN publik/secret mati bukan temuan.

**Modul kondisional**(sinyal arsitektur saja): SSTI (kanal, polyglot,
fingerprint, kontrol boolean ≥2 pasang), prototype pollution
(sumber→gadget lengkap, tanpa gadget lead), templat injeksi canary
(kontrol berpasangan, berhenti bukti evaluasi pertama),
NoSQL, challenge web alur berizin (batas integrasi: bertipe,
allowlist+penjaga SSRF, local-first, 200≠solved, redaksi rahasia,
fail-closed; blokir agen = berhenti/resmi/ambil-alih manual; kunci
provider keputusan biaya; pola UcelX/captcha-solver MIT), konektor AI
(modul LLM memimpin; menyeberang tenant temuan, prompt saja lead).

**Rangkai antar-famili**sebelum dinilai (reset→sesi, BOLA→logika,
SSRF→internal, smuggling→bypass); tiap instans tetap dibuktikan.
Temuan aplikasi kembali ke famili 13/16.
