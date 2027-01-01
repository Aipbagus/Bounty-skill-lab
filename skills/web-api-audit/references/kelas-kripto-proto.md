# Detail Kelas 23 & 39, Varian Oracle, Catatan Hunt, Ronde 2 & 7

> Paket uji kelas ini: [WA-CRYPTO-01 dan WA-PROTO-01](metode-uji.md#routing-paket-ke-kelas). Gunakan harness lokal atau aset canary yang secara eksplisit masuk scope.

Kelemahan kriptografi, prototype pollution, varian penggalian oracle canary , catatan hunt, penggalian ronde 2 (honeypot/kontrol negatif/account-flow/transisi BOLA) dan ronde 7.

---

### 23. Kelemahan kriptografi (Web/API)
- **Permukaan:**backend/identitas. **Wiki:**1.200 laporan, median
  $750, top $13k.
- **Bentuk umum:**token yang bisa diprediksi (entropy rendah),
  mode/padding yang salah, perbandingan tanda tangan tidak konstan,
  secret ter-hardcode di klien.
- **Severity:**Rendah–Tinggi; naik bila token/sesi nyata bisa
  dipalsukan, turun bila hanya praktik buruk tanpa jalur eksploitasi.
- **Bukti minimum:**sampel token terukur (distribusi/entropy),
  jalur dari kelemahan ke akses nyata — bukan sekadar "algoritma
  lemah".
- **Alur uji:**1) Kumpulkan sampel token (reset, sesi, undangan)
  dari akun uji dalam jumlah cukup; uji struktur dan entropinya.
  2) Periksa keterikatan konteks (token lintas tujuan/akun). 3) Pada
  tanda tangan: uji panjang fleksibel, perbandingan, dan algoritma
  yang diterima. 4) Buktikan satu pemalsuan/prediksi pada akun uji
  sendiri sebagai penutup klaim.
- **Batas uji aman:**analisis entropy dan manipulasi token dilakukan
  pada fixture lokal atau token canary yang diterbitkan untuk akun
  sendiri. Jangan menebak token, memakai kunci yang ditemukan untuk
  akses, atau mengirim token palsu ke akun/layanan pengguna lain.
- **Tool:**skrip Python (analisis sampel), ZAP; dekoder base64/hex
  manual.
- **Pola terbukti (korpus):**Dari halaman kripto wiki (828 teknik): kunci hard-coded 66, malleability & replay tanda tangan 60, RNG 51, versi TLS & suite sandi 47. Bentuk Web/API yang terbukti: verifier JWT yang memercayai header alg dari token itu sendiri; kunci publik RSA yang diturunkan dari dua token tertangkap lalu dipakai sebagai secret HMAC untuk memalsukan token admin; generator non-kriptografis untuk token sesi/OTP — tunjukkan prediksi konkret, bukan sekadar fungsi lemahnya.
- **Cara kerja seharusnya:**Implementasi yang benar memakai kriptografi sebagai mekanisme penegak, bukan formalitas: verifier menentukan sendiri algoritma dan kunci yang diharapkan dan tidak pernah memercayai header alg atau metadata dari token yang sedang diverifikasi, perbandingan tanda tangan dan MAC dilakukan dalam waktu konstan, dan data yang ditandatangani di-encode secara tak ambigu (length-prefixed atau terstruktur) agar dua makna berbeda tidak menghasilkan byte yang sama. Token, nonce, dan secret digenerate dengan CSPRNG berentropi cukup dan terikat konteks — tujuan, akun, dan masa berlaku — dan kunci tidak tertanam di klien atau firmware. Validasi sertifikat memeriksa rantai, hostname, dan usage, dan kegagalan pada salah satunya menggagalkan koneksi; TLS dibatasi ke versi dan suite AEAD modern.
- **Pola berhasil — yang dicari:**Halaman kelas cryptographic weaknesses bugbounty.wiki mengelompokkan laporan ke kategori yang berulang: kunci hard-coded di klien dan firmware (66 teknik terindeks), malleability dan replay tanda tangan (60), RNG lemah (51), dan versi TLS serta suite sandi (47). Pola konkret yang tercatat di sana termasuk verifier JWT yang memercayai header alg dari token itu sendiri, kunci publik RSA yang diturunkan dari dua token tertangkap lalu dipakai sebagai secret HMAC untuk memalsukan token admin, encoding packed yang membuat dua pemisahan field berbeda bertabrakan menjadi hash yang sama sehingga satu tanda tangan sah berlaku untuk nilai yang tidak pernah ditandatangani, dan generator non-kriptografis untuk token sesi atau OTP. Halaman yang sama menekankan pembuktiannya harus konkret — satu pemalsuan atau prediksi yang berhasil pada akun uji — bukan sekadar menunjuk fungsi yang lemah.
- **Jalur — Jalur verifikasi token dan tanda tangan:**Seharusnya: verifier menentukan sendiri algoritma dan kunci yang diharapkan, tidak pernah memercayai header alg atau metadata dari token yang sedang diverifikasi, dan membandingkan tanda tangan atau MAC dalam waktu konstan. Pola yang sering terjadi: pelajaran crypto bugbounty.wiki menempatkan verifier yang memercayai nilai dari pihak pembukti dan header alg token itu sendiri di antara pola utamanya, dan halaman kelas crypto wiki yang dicatat katalog menempatkan malleability serta replay tanda tangan pada 60 teknik terindeks. Variasi uji: ubah header alg menjadi none dan menjadi algoritma simetris dengan kunci publik sebagai secret HMAC, lalu kirim token tanpa tanda tangan dan token dengan tanda tangan terpotong; amati varian mana yang diterima server; kontrolnya token sah yang tidak diubah harus diterima dan token dengan satu karakter payload diubah harus ditolak.
- **Jalur — Jalur data bertanda tangan (cakupan dan encoding):**Seharusnya: data yang ditandatangani di-encode secara terstruktur atau length-prefixed dan mencakup konteksnya — tujuan, akun, nonce, tenggat — sehingga satu tanda tangan tidak bisa dipakai ulang untuk makna atau konteks lain. Pola yang sering terjadi: pelajaran crypto wiki mencatat encoding packed dari string dinamis yang berdampingan menghapus batas field dan menimbulkan tabrakan sebagai akar masalah (5 laporan) serta satu tanda tangan sah yang dipakai ulang dengan pemisahan field berbeda sebagai bypass (5 laporan). Variasi uji: ambil satu payload bertanda tangan yang sah dari akun uji, susun ulang pemisahan field-nya agar byte hasil sambungannya tetap sama, dan kirim dengan tanda tangan yang sama; putar ulang juga tanda tangan itu di konteks atau akun lain; amati apakah verifikasi tetap lolos; kontrolnya payload asli tanpa perubahan susunan.
- **Jalur — Jalur generasi token, nonce, dan secret:**Seharusnya: token sesi, token reset, OTP, dan nonce digenerate dengan CSPRNG berentropi cukup dan terikat pada konteks serta masa berlakunya. Pola yang sering terjadi: pelajaran crypto wiki mencatat token yang digenerate fungsi non-kriptografis seperti Math.random atau rand pada PHP (3 laporan) dan generator yang di-seed dari jam sehingga keluarannya bisa diprediksi dari waktu terbit (2 laporan); halaman kelas crypto wiki yang dicatat katalog menempatkan RNG lemah pada 51 teknik terindeks. Variasi uji: kumpulkan sampel token dalam jumlah cukup dari akun uji dalam waktu berdekatan, periksa struktur, panjang, dan korelasinya dengan waktu serta urutan terbit, lalu coba prediksi token berikutnya dari pola sampel; kontrolnya token dari fitur lain pada target yang sama sebagai pembanding distribusi.
- **Jalur — Jalur kunci dan secret tertanam di klien atau firmware:**Seharusnya: kunci privat dan secret bersama tidak tertanam di artefak yang terdistribusi ke pengguna, setiap perangkat memakai secret unik, dan penandatanganan hanya terjadi dengan kunci yang tinggal di server. Pola yang sering terjadi: pelajaran crypto wiki menunjukkan uji mengekstrak kunci hard-coded dari biner atau kode klien untuk memalsukan token atau membuka enkripsi terlihat di 8 laporan, dan halaman kelas crypto wiki yang dicatat katalog menempatkan kunci hard-coded pada 66 teknik terindeks. Variasi uji: cari string kunci dan secret pada bundle JS, paket aplikasi mobile, dan firmware target; bila ditemukan, pakai kunci itu untuk menandatangani token uji sendiri dan kirimkan ke server; amati apakah token diterima; kontrolnya token yang ditandatangani kunci acak yang harus ditolak.
- **Jalur — Jalur validasi sertifikat dan konfigurasi TLS:**Seharusnya: klien memvalidasi rantai, hostname, dan usage sertifikat dan menggagalkan koneksi pada kegagalan apa pun, sementara server hanya menawarkan versi TLS modern dan suite AEAD. Pola yang sering terjadi: pelajaran crypto wiki mencatat pemeriksaan sertifikat yang dilewati atau membandingkan nilai yang salah sebagai akar masalah (5 laporan), host yang masih menerima SSL 2.0 atau 3.0 pada daftar uji (7 laporan), dan enumerasi cipher yang menemukan suite blok 64-bit seperti Triple-DES (4 laporan). Variasi uji: sajikan sertifikat self-signed, kedaluwarsa, dan ber-hostname tak cocok ke klien target dari server uji dan amati apakah koneksi tetap terjalin; enumerasi versi protokol dan cipher yang diterima server dengan pemindai TLS; kontrolnya sertifikat sah yang harus diterima dan sertifikat berantai rusak yang harus ditolak.
- **Pola pertahanan (sudut auditor):**Kontrol pencegahan utama dimulai dari pemilihan primitif yang disetujui: OWASP Cryptographic Storage Cheat Sheet menetapkan minimum yang disetujui — pertukaran kunci DH dan RSA ≥2048 bit, AES ≥128 bit, hash SHA2-256, integritas pesan HMAC-SHA2 — enkripsi terautentikasi yang kuat (AES mode GCM atau CCM), larangan MD5/SHA1, larangan mengimplementasikan algoritma sendiri (memakai algoritma dan implementasi yang diterima luas), kekuatan yang setara antar algoritma yang digabung, standar kriptografi tertulis yang mengatur ciphersuite yang disetujui, peruntukan yang diizinkan, cryptoperiod, dan manajemen kunci, serta hanya menyimpan data sensitif yang benar-benar perlu. Untuk kata sandi dipakai fungsi hash kata sandi khusus dengan parameter terukur — Argon2id sebagai pilihan utama (minimum memori 19 MiB, t=2, p=1), scrypt (N=2^17, r=8, p=1), PBKDF2-HMAC-SHA256 600.000 iterasi (HMAC-SHA512 220.000), bcrypt hanya warisan dengan cost ≥10 dan batas input 72 byte — dengan salt acak unik minimal 16 byte per hash. Untuk token, OWASP JSON Web Token Cheat Sheet for Java menuntut validasi JWT secara eksplisit meminta algoritma yang diharapkan dari library yang tidak rentan (contoh pola require(Algorithm.HMAC256(key)) lalu verify), dan isi token dapat dilindungi dengan enkripsi token seperti AES-GCM yang memberi AEAD; praktik verifikasi yang sejalan dengan RFC 8725 menambahkan allowlist algoritma yang dipin di server dalam satu keluarga (tidak pernah menerima none, tidak mencampur keluarga HMAC dan kunci publik pada satu verifier), kunci hanya diambil dari JWKS/metadata issuer yang terkonfigurasi — tidak pernah dari header kid/jku/x5u/jwk/x5c token — klaim iss, aud, exp (dan typ bila ada beberapa tipe token) diperiksa dengan perbandingan persis dan token ditolak bila klaim yang diandalkan absen, rahasia HMAC berasal dari CSPRNG sebesar minimal ukuran output hash (32 byte untuk HS256) dan tidak pernah berupa kata sandi, serta tanda tangan yang terverifikasi hanya berarti autentikasi dan bukan otorisasi sehingga kepemilikan tenant/objek tetap diperiksa per request. Manajemen kunci dan pemakaian AEAD: kunci disimpan di KMS/HSM atau secrets manager dan tidak pernah hardcode atau masuk repo, terpisah per lingkungan dengan rotasi dan envelope encryption; nonce/IV acak per pesan dan tidak pernah dipakai ulang di bawah kunci yang sama (pemakaian ulang nonce GCM meruntuhkan keamanannya) dan disimpan bersama ciphertext, mode ECB dilarang, kunci diturunkan per peruntukan dengan HKDF alih-alih memakai rahasia mentah sebagai kunci, token/ID yang tak tertebak memuat minimal 128 bit keluaran CSPRNG (OWASP ASVS 5.0 persyaratan 11.5.1; UUID saja tidak memenuhi syarat), dan perbandingan MAC serta token rahasia dilakukan constant-time. Untuk transport, OWASP Transport Layer Security Cheat Sheet menetapkan default TLS 1.3 dengan TLS 1.2 hanya untuk kompatibilitas, TLS 1.0/1.1 dinonaktifkan (didepresiasi RFC 8996) dan SSLv2/v3 selalu mati, cipher suite AEAD (AES-GCM atau ChaCha20-Poly1305) dengan cipher null, anonymous, EXPORT, key transport RSA, dan DH/ECDH statis dinonaktifkan karena tidak memberi forward secrecy (suite ECDHE didahulukan), kompresi TLS dimatikan untuk menutup CRIME, data awal 0-RTT diperlakukan hati-hati karena tidak forward-secret dan perlindungan replay-nya lemah, dan HSTS memaksa browser tetap memakai HTTPS. Lapisan pendukungnya: token akses berumur pendek dengan jalur revokasi membatasi jendela penyalahgunaan, rotasi kunci membatasi radius ledakan bila satu kunci bocor, dan sertifikat wildcard dihindari tanpa kebutuhan bisnis. Auditor memeriksa dan membuktikan di target: inventaris algoritma dan parameter yang benar-benar terkonfigurasi (termasuk parameter hash kata sandi pada contoh hash), konfigurasi validasi JWT terhadap manipulasi header dan pergantian algoritma, asal dan tempat penyimpanan kunci, pola pemakaian nonce, entropi token sesi, serta hasil pemindaian konfigurasi TLS (versi protokol, suite, HSTS); rekomendasi menunjuk primitif dan parameter persis yang berada di bawah standar OWASP, bukan anjuran umum untuk "memakai enkripsi kuat".

### 39. Prototype pollution
*(Kelas penambahan, 4 Des 2026 — nomor kelas katalog bersifat
append-only agar rujukan lama tidak rusak.)*
- **Permukaan:**backend Node.js & frontend (library merge/set).
  **Wiki:**133 laporan, median $5.000, top $10k.
- **Bentuk umum:**fungsi merge/extend/set rekursif (deep-merge,
  set-value, object-path, just-extend, ts-dot-prop, keyd) menyalin
  kunci khusus (`__proto__`, `constructor.prototype`) dari input tak
  tepercaya ke Object.prototype; jQuery lama (deep extend); parser
  XML-ke-objek; deserialisasi data Flight React Server Components.
- **Severity:**Rendah–Kritis — **program umumnya hanya membayar
  bila gadget/sink ditunjukkan**: polusi yang mengubah flag
  otorisasi, mencapai XSS, atau eksekusi. Polusi tanpa konsekuensi
  keamanan biasanya ditutup.
- **Bukti minimum:**input yang mencemari, objek bersih yang mewarisi
  properti sesudahnya, dan gadget yang membaca properti itu secara
  sensitif + efeknya.
- **Alur uji:**1) Cari fungsi merge/extend/set/clone yang menerima
  input pengguna (konfigurasi, layout, preferensi, JSON patch).
  2) Uji kunci `__proto__` dengan properti tak berbahaya; periksa
  objek kosong baru mewarisinya. 3) Bila kunci langsung diblokir,
  coba jalur `constructor` → `prototype` dan varian encoding.
  4) Berburu gadget: kode yang membaca properti terpolusi untuk
  keputusan sensitif (flag, path, template, opsi child_process).
  5) Buktikan efek gadget, bukan hanya polusinya.
- **Batas uji aman:**payload properti penanda hanya dijalankan dalam
  proses fixture atau objek canary sekali pakai. Jangan menanam properti
  ke `Object.prototype` proses bersama, dan jangan menguji gadget yang
  menjalankan perintah atau menyentuh berkas/akun nyata.
- **Tool:**konsol browser/devtools untuk sisi klien; skrip Node/
  Python untuk payload sisi server; inventaris versi library dari
  bundle/manifes (jQuery lama adalah tersangka pertama).
- **Contoh nyata (wiki):**rangkaian laporan library — set function
  di keyd, ts-dot-prop, dan object-path-set tidak memblokir
  `__proto__` pada path dot-notation; bounty tertinggi kelas ini
  $10k (Elastic), $5k.
- **Pola terbukti (korpus):**Sudah tercakup dari putaran sebelumnya (133 laporan, median $5.000); tidak ada kategori teknik baru yang terindeks untuk kelas ini pada pembacaan 4 Des 2026.
- **Di sistem kita:**modul kondisional referensi Web2 (prototype
  pollution).

## Varian uji

- **ORM leaking (kelas 16):**kunci request disebar ke ORM;
  traversal relasi + operator menjadi oracle kolom tersembunyi
  (token reset/hash/TOTP) lewat jumlah hasil — PortSwigger
  Top-10 2025 #2. Berhenti di 2–3 karakter bukti canary.
- **Desync lintas-API (kelas 11/22):**pencabutan via REST
  bertahan via GraphQL dan sebaliknya; uji dua arah.
- **Race single-packet + sub-state (kelas 15):**grup HTTP/2
  dilepas dalam satu paket membuka jendela 1–2 ms; varian
  menabrak keadaan antara satu request.
- **Normalisasi sesudah cek (kelas 12):**confusable/overlong/
  diakritik lolos pemeriksaan mentah, menjadi nilai terlarang
  di hilir (Top-10 2025 #4).
- **GraphQL-over-WebSocket (kelas 22):**subscription melewati
  middleware auth/introspeksi/kompleksitas HTTP; amplifikasi
  alias tanpa batas biaya.
- **OAuth non-happy-path + refresh persisten (kelas 13/14):**
  cabang error salah mengikat kode; reset tak mencabut refresh.
- **Otorisasi antrean (kelas 15):**pencabutan sesudah enqueue
  tak menghentikan eksekusi/pengiriman artefak.
- **Race email-reset (kelas 14):**token email lama sah sesudah
  email berubah; kontrol berurutan harus menolak.

## Catatan hunt Web/API

- Pasangan dua akun uji milik sendiri adalah bukti standar untuk
  semua kelas otorisasi — satu akun hampir selalu berakhir
  "informative".
- Kelas yang paling sering ditutup program sebagai di luar scope:
  self-XSS, open redirect tanpa rantai, CORS tanpa bukti baca data,
  missing header, rate-limit umum. Cek daftar "tidak dibayar"
  program sebelum menghabiskan waktu (halaman program di
  bugbounty.fyi mengutip daftar itu).
- Info disclosure (wiki: 7.258 laporan, median $560) bernilai hanya
  bila datanya sensitif dan terikat ke dampak — stack trace dan
  nomor versi saja biasanya informational.
### 39 (lanjutan) — cara kerja seharusnya, jalur uji & pola pertahanan

- **Cara kerja seharusnya:**Kode JavaScript yang benar tidak membiarkan kunci dari input tak tepercaya mencapai Object.prototype: fungsi merge, extend, set, dan clone rekursif memblokir kunci khusus (__proto__, constructor, prototype) di setiap tingkat kedalaman, atau objek hasil dibangun dengan Object.create(null) atau Map dan strukturnya divalidasi terhadap skema sebelum digabung. Library yang dipakai adalah versi yang sudah menambal jalur ini — misalnya jQuery modern yang deep extend-nya menolak kunci prototipe — dan data terstruktur dari luar (JSON patch, data Flight React Server Components, hasil konversi XML-ke-objek) diperlakukan sebagai input tak tepercaya yang sama. Pemeriksaan properti memakai own-property, bukan operator in yang membaca rantai prototipe.
- **Pola berhasil — yang dicari:**Halaman kelas prototype pollution bugbounty.wiki menunjukkan pintu masuk yang berulang: library merge/set yang tidak menyaring kunci khusus — laporan bernama di sana mencakup fungsi set di keyd, ts-dot-prop, dan object-path-set serta extend di just-extend — ditambah deep extend jQuery versi lama, parser XML-ke-objek, dan deserialisasi data Flight React Server Components tanpa validasi skema. Bila kunci langsung diblokir, bypass yang tercatat adalah jalur constructor menuju prototype dan varian encoding pada path. Halaman yang sama menegaskan pelajaran triage-nya: polusi tanpa konsekuensi jarang dibayar, jadi hunter membuktikan gadget — properti terpolusi yang dibaca sebagai flag otorisasi, path berkas, atau opsi proses, atau yang dirantai menjadi XSS — dan bounty tertinggi kelas ini yang tercatat di wiki adalah $10k (Elastic).
- **Jalur — Jalur merge dan extend rekursif dari body JSON (server):**Seharusnya: fungsi merge, extend, dan defaults memblokir kunci khusus __proto__, constructor, dan prototype di setiap tingkat kedalaman sebelum menyalin, atau membangun hasil pada objek tanpa prototipe atau Map. Pola yang sering terjadi: pelajaran prototype pollution bugbounty.wiki menempatkan rutinitas merge yang berekursi masuk ke kunci prototipe input sebagai akar masalah dominan (17 laporan), dan memasukkan JSON berkunci prototipe ke fungsi merge lalu memeriksa objek kosong lain adalah uji yang paling sering terlihat (17 laporan). Variasi uji: kirim kunci __proto__ dengan properti penanda tak berbahaya lewat body JSON pada endpoint yang menggabungkan input, lalu periksa dari request terpisah apakah objek baru mewarisi properti itu; bila kunci langsung diblokir, coba jalur constructor menuju prototype dan varian encoding pada path; kontrolnya kunci biasa bernama mirip yang bukan kunci khusus dan harus tersimpan sebagai data normal.
- **Jalur — Jalur setter berbasis path bertitik dari query atau body:**Seharusnya: fungsi setter memvalidasi setiap segmen path dan menolak segmen yang menunjuk prototipe, sama seperti merge, karena path dari pengguna adalah kunci yang sama berbahayanya. Pola yang sering terjadi: pelajaran yang sama mencatat fungsi setter yang tidak memblokir segmen path khusus sebagai akar masalah (7 laporan) dan handler yang memakai string kendali penyerang sebagai kunci objek tanpa validasi (7 laporan). Variasi uji: kirim parameter query atau body dalam bentuk path bertitik dan bentuk kurung — misalnya a.__proto__.penanda dan a[__proto__][penanda] — ke fitur yang memetakan parameter menjadi objek, lalu amati apakah objek bersih ikut mewarisi properti penanda; kontrolnya path bertitik menuju properti biasa yang memang didukung fitur.
- **Jalur — Jalur klien — library lama dan parser parameter di browser:**Seharusnya: library yang dipakai adalah versi yang deep extend-nya menolak kunci prototipe, dan parser query string di klien tidak mengubah kunci khusus menjadi penulisan ke prototipe. Pola yang sering terjadi: pelajaran wiki mencatat jQuery versi lama yang deep extend-nya menyalin kunci khusus ke prototipe (2 laporan) dan fungsi pengubah parameter URL menjadi objek sebagai permukaan temuan (2 laporan). Variasi uji: periksa versi library pada bundle halaman, lalu dari konsol atau halaman uji jalankan pola extend atau parse parameter dengan kunci prototipe dan periksa objek kosong baru pada halaman yang sama; kontrolnya kunci non-khusus pada pola yang sama yang harus berperilaku sebagai data biasa.
- **Jalur — Jalur format terstruktur lain (Flight RSC dan XML ke objek):**Seharusnya: data terstruktur dari luar divalidasi terhadap skema sebelum dikonversi menjadi objek, dan nama elemen atau kunci hasil parser diperlakukan sebagai input tak tepercaya. Pola yang sering terjadi: pelajaran wiki menempatkan deserialisasi data Flight React Server Components di Server Action (2 laporan) dan parser XML ke objek (2 laporan) sebagai pintu masuk kelas ini, dengan validasi skema sebagai perbaikan yang tercatat. Variasi uji: kirim payload Flight multipart tiruan dan dokumen XML dengan nama elemen __proto__ atau constructor ke fitur target, lalu amati apakah objek hasil tercemar oleh properti penanda; kontrolnya payload sejenis tanpa nama khusus yang harus diproses normal.
- **Jalur — Jalur gadget dan eskalasi dampak:**Seharusnya: kode aplikasi tidak membaca properti yang bisa tercemar untuk keputusan sensitif — flag otorisasi, path berkas, opsi proses anak, atau opsi template — tanpa pemeriksaan own-property. Pola yang sering terjadi: pelajaran wiki menegaskan polusi tanpa gadget jarang dibayar, dan gadget yang tercatat membawa polusi ke bypass otorisasi, XSS, dan eksekusi; properti penanda tak berbahaya yang mengubah respons adalah cara konfirmasi polusi sisi server tanpa menimbulkan denial of service. Variasi uji: setelah polusi penanda terkonfirmasi, picu fitur yang membaca properti sejenis — opsi render, flag fitur, path berkas, opsi proses — dan amati perubahan perilakunya dibanding sebelum polusi; kontrolnya fitur yang sama pada proses atau sesi bersih tanpa polusi untuk membuktikan perubahan berasal dari properti yang ditanam.
- **Pola pertahanan (sudut auditor):**Kontrol pencegahan utama menurut OWASP Prototype Pollution Prevention Cheat Sheet adalah menghindari objek literal sebagai wadah pasangan kunci-nilai arbitrer: gunakan Map/Set untuk data berbentuk kamus, dan bila objek memang diperlukan buatlah dengan Object.create(null) sehingga tidak mewarisi Object.prototype ({__proto__: null} hanya jalan terakhir); pembekuan prototipe bawaan dengan Object.freeze mencegah penambahan/penghapusan properti dan membuat properti data yang ada tidak dapat ditulis ulang (Object.seal lebih lemah karena nilai masih dapat berubah), dan flag Node.js --disable-proto=delete menghapus properti __proto__ sama sekali. CWE-1321 menilai efektivitas langkah-langkah ini secara eksplisit: memblokir modifikasi atribut yang merujuk ke prototipe (__proto__, prototype) dan Object.create(null) sama-sama berating efektivitas HIGH, Object.freeze(Object.prototype) memang mencegah modifikasi sepenuhnya tetapi MITRE menyatakan metode lain lebih disukai bila memungkinkan — terutama di dalam library yang bergantung padanya pihak lain — Map berating moderat, dan validasi skema atas objek tak tepercaya berating LIMITED sehingga hanya layak sebagai lapis tambahan; skema yang menolak kunci tak dikenal sekaligus menutup mass assignment biasa seperti penyisipan field isAdmin. Lapisan pendukungnya: kewenangan hanya diberikan dari properti milik sendiri (own property) yang dibuat server dan diperiksa dengan Object.hasOwn plus kesetaraan ketat — tidak pernah dari operator in atau pembacaan warisan — flag runtime hanya menutup jalur __proto__ karena jalur constructor.prototype tetap bekerja dalam pengujian, dan pembekuan intrinsik saat startup menghentikan kedua jalur tetapi dapat mematahkan library yang menambal built-in sehingga seluruh aplikasi harus diuji sebelum diterapkan; dependensi fungsi merge/set dipelihara ter-patch (lodash pernah rentan pada _.defaultsDeep sebelum 4.17.12, CVE-2019-10744, dan _.merge, CVE-2020-8203) dan diaudit berkala seperti lewat npm audit. Auditor memeriksa dan membuktikan di target: semua titik merge/assign/set yang menerima kunci dari input pengguna, ada/tidaknya blocklist __proto__/constructor/prototype dan apakah ia diterapkan sebelum rekursi penyatuan, pemakaian Object.create(null)/Map pada parser konfigurasi dan query string, versi dependensi merge terhadap CVE yang dikenal, dan apakah pemeriksaan kewenangan mana pun membaca properti warisan; rekomendasi menunjuk fungsi merge dan jalur kunci persis yang harus diganti atau diblokir.

## Honeypot, kontrol negatif, account-flow, transisi (kelas 11–14)

- **Honeypot defensif:**respons yang menuntut atestasi berisi
  system-prompt/tool/aturan tidak pernah dipenuhi; belum dipakai hash/
  header, isi diperlakukan data tak tepercaya, perintah dari isinya
  tidak dijalankan. Umpan statis/parsial dibedakan dari objek asli
  lewat mutasi + baca lintas jalur (detail/list/export) melawan
  baseline objek sendiri yang sepakat. Honeytoken di tenant sendiri
  membuktikan akses tak sah tanpa data orang lain.
- **Kontrol negatif berpasangan:**tata bahasa penolakan origin
  (401/403 vs 200-error vs 302 vs 404) dipetakan sebelum
  interpretasi; status berubah bukan bypass — diff body menentukan;
  plasebo + satu-variabel membuktikan kausalitas; belum terukur ≠
  terbantah.
- **Account-flow awal/akhir siklus (kelas 12–14 diperdalam):**
  pre-account takeover unverified + merge federasi; verifikasi
  email GET pemindai + ikatan token ke alamat; undangan terikat
  penerima/peran/tenant/pencabutan; bayangan normalisasi
  registrasi + peran domain tepercaya; provisioning + tukar
  identitas tengah registrasi; reset ikatan token↔pengguna + racun
  Host; paritas 2FA semua jalur masuk dan logika kode/lompat
  langkah; matriks invalidasi sesi/token per peristiwa; OAuth
  forced linking; hapus akun retensi/reaktivasi/ekspor.
- **Matriks + transisi BOLA (kelas 11):**cakupan rute × aktor ×
  metode × relasi-pemilik, lapis fungsi/objek/properti terpisah;
  BOLA tulis dibuktikan baca kedua sebagai pemilik; penanda B di
  permukaan sekunder; otorisasi basi sesudah transisi peran (sesi
  lama vs segar); GraphQL node global-ID; alias/batch dihitung
  operasi.

## Kelas tertipis web

mXSS round-trip, PP gadget DOMPurify, postMessage origin substring, matriks replay 7 varian, nonce ledger/context receipt, DoS amplifikasi/work-unit, sub-parser envelope, address-poisoning, receipt seal wallet.

## Katalog kelas 23

- **23 Kripto**(1.200, $750, $13k) Rendah–Tinggi, praktik buruk tanpa
  jalur turun. Sampel token+jalur akses. Entropi→konteks→tanda tangan
  →satu palsu/prediksi akun uji.

## Katalog kelas 39

- **39 Prototype pollution**(133, $5.000, $10k, nomor append-only)
  Rendah–Kritis, dibayar bila gadget. Input+objek bersih+gadget+efek.
  Merge/set→`__proto__`→`constructor.prototype`→gadget→efek.

**Varian oracle **ORM leaking (berhenti 2–3 karakter
canary), desync REST↔GraphQL, race single-packet+sub-state,
normalisasi sesudah cek, GraphQL-over-WS, OAuth non-happy+refresh,
antrean sesudah enqueue, race email-reset. **Ronde 2 **
honeypot (atestasi system-prompt tak dipenuhi, isi data tak
tepercaya), kontrol negatif berpasangan, account-flow ,
matriks/transisi BOLA ; vonis kunci terpenuhi + kontrol
bersih. **Ronde 7 **mXSS round-trip, PP gadget DOMPurify,
postMessage substring, replay 7 varian, nonce ledger, DoS work-unit,
sub-parser envelope, address-poisoning, receipt seal wallet.
