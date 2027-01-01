# Detail Kelas 11–12 — BOLA/IDOR & Otorisasi Fungsi/Properti

> Paket siap pakai: [WA-AUTH-01](metode-uji.md#routing-paket-ke-kelas)

Katalog kelas: statistik wiki (dibaca 4 Des 2026), bentuk, severity, bukti minimum, alur uji, tool, contoh nyata, pola korpus, cara kerja seharusnya, pola berhasil, jalur uji per tahap, dan pola pertahanan sudut auditor.

---

# 02 — Web & API

Permukaan terbesar kedua di korpus disclosed: broken access control
adalah kelas terbanyak kedua di wiki (10.012 laporan, top $500k) dan
IDOR disebut bugbounty.fyi sebagai kelas berbayar paling umum.
Checklist 18 famili ada di `../SKILL.md` dan detail famili —
berkas ini memuat katalog kelas 11–12; setiap kelas menunjuk
familinya dan memuat
**alur uji**, **tool**(toolchain terpasang kami), dan **contoh
nyata**dari halaman kelas bugbounty.wiki (dibaca 4 Des 2026).

**Tool dasar Web/API:**OWASP ZAP (proxy, perintah `zap`) untuk
menangkap dan memutar ulang request; `curl` + skrip Python untuk
otomasi uji; katana + gau (penemuan endpoint/URL historis); httpx
(probing); nuclei + template (lead CVE/miskonfigurasi — bukan bukti);
ffuf + SecLists (fuzzing parameter/konten); Dalfox (XSS); sqlmap
(`sqlmap`, bila tersedia secara lokal) untuk konfirmasi SQLi. Burp
Suite tidak dipasang — ZAP menutup peran proxy-nya.

## Permukaan

1. **Identitas, federasi, sesi & pemulihan**— OAuth/OIDC/SAML,
   validasi token, reset kata sandi, pengaitan akun, revokasi sesi.
2. **API & layanan backend**— REST, GraphQL, RPC, WebSocket,
   webhook, worker/asinkron.
3. **Frontend & batas kepercayaan browser**— XSS/DOM, CORS, CSRF,
   postMessage, isolasi origin.

## Kelas — identitas & otorisasi

### 11. BOLA / IDOR
- **Permukaan:**API. **Wiki:**IDOR 1.723 laporan, median $1.500,
  top $50k; induknya broken access control 10.012 / $900 / $500k.
- **Bentuk umum:**baca objek akun lain; ubah/hapus lintas tenant;
  objek turunan (lampiran, sub-resource) tanpa verifikasi induk.
- **Severity:**Rendah–Kritis. Naik: data sensitif, kemampuan tulis,
  cakupan lintas tenant. Turun: data publik atau milik sendiri.
- **Bukti minimum:**dua akun uji milik sendiri, kepemilikan objek,
  kebijakan yang seharusnya berlaku, pasangan hasil (diizinkan vs
  tidak semestinya diizinkan).
- **Alur uji:**1) Siapkan dua akun uji (A dan B) + satu sesi tanpa
  login. 2) Petakan setiap request yang membawa identifier (user id,
  file id, nomor order, tenant id, email, token) dari lalu lintas
  normal akun A. 3) Putar ulang request A dengan sesi B dan tanpa
  sesi; ganti identifier dengan milik B dan sebaliknya. 4) Bila 403:
  jangan berhenti — coba ganti metode, tambah parameter, ubah bentuk
  path (slash akhir, traversal, whitespace), dan dekode identifier
  terenkode (base64/JSON di dalamnya), ubah nilai internalnya,
  enkode ulang. 5) Prioritaskan update profil, endpoint hapus, dan
  lookup order/invoice — tiga tempat check kepemilikan paling sering
  hilang menurut korpus. 6) Catat pasangan hasil sebagai bukti.
- **Tool:**ZAP (replay lintas sesi), skrip Python untuk enumerasi
  identifier tetangga (id numerik ±, id rendah milik admin awal),
  katana untuk endpoint tak terhubung dari bundle JS.
- **Contoh nyata (wiki):**"Hacking on a plane" — mengganti parameter
  user_name membuka data pribadi + pembayaran pengguna mana pun, dan
  mengganti field user pada endpoint reset memasang kata sandi baru
  untuk akun mana pun (ATO jutaan akun); bounty IDOR tertinggi di
  korpus: $50k (Google), $30k (Meta), $25k. Kasus bernama di wiki: KuCoin — situsnya mem-proxy permintaan ke API pusat bantuan Zendesk memakai koneksi terautentikasi admin, sehingga pengguna tanpa login dapat mengakses semua endpoint Zendesk termasuk tiket dukungan dan token sesi pengguna.
- **Pola terbukti (korpus):**Kategori teknik korpus BAC (8.338 teknik terindeks): bypass login & autentikasi 2.284, panel admin & dashboard 163, otorisasi GraphQL 150. Bypass variasinya termasuk izin tersimpan yang hidup lagi setelah peran dicabut lalu diberikan kembali, dan front-running inisialisasi untuk menjadi admin lebih dulu.
- **Di sistem kita:**famili 1 (kelas utama kami).
- **Cara kerja seharusnya:**Setiap request yang menyebut sebuah objek (user id, file id, nomor order, tenant id) harus lolos pemeriksaan kepemilikan di server pada request itu juga: server menurunkan pemilik/tenant dari sesi terautentikasi, bukan dari input klien, lalu membandingkannya dengan pemilik objek sebelum membaca atau mengubahnya. Pemeriksaan ini berlaku di semua handler dan resolver, termasuk field bersarang GraphQL dan sub-resource seperti lampiran dan komentar, bukan hanya endpoint utama. Identifier yang sulit ditebak (UUID acak) hanya pelengkap; penegak utamanya tetap otorisasi per objek, dan sesi yang valid saja tidak pernah cukup.
- **Pola berhasil — yang dicari:**Menurut halaman IDOR bugbounty.wiki, tempat terseringnya adalah update profil/settings, endpoint hapus, dan lookup order/invoice — ganti identifier di sana dengan milik akun uji kedua, termasuk mengganti email korban lalu memicu reset kata sandi untuk membuktikan rantai takeover. PayloadsAllTheThings menambahkan permukaan identifier yang bisa diprediksi: UUID v1 dan MongoDB ObjectId yang strukturnya berbasis waktu, identifier hasil hash sederhana seperti md5(email), parameter wildcard (`*`, `%`) yang kadang mengembalikan data semua pengguna, parameter pollution, dan pengubahan id numerik menjadi array. Bila muncul 403, wiki menyarankan tidak berhenti: ubah metode HTTP, ubah bentuk path, atau dekode identifier base64, sunting nilai JSON di dalamnya, lalu enkode ulang. Endpoint tak terhubung yang ditemukan dari bundle JS juga wajib dipetakan, karena endpoint internal sering luput dari pemeriksaan yang sama.
- **Jalur — Baca objek lewat identifier (detail GET):**Seharusnya: Server menurunkan pemilik/tenant objek dari sesi terautentikasi, membandingkannya dengan pemilik objek yang diminta, dan hanya mengembalikan objek bila keduanya cocok; sesi valid saja tidak pernah cukup. Pola yang sering terjadi: Check kepemilikan hilang di endpoint detail sehingga identifier pengguna lain dibaca bebas; halaman IDOR bugbounty.wiki menunjukkan jalur tulis (update profil) sebagai kategori terbesarnya, dan jalur baca mengikuti pola yang sama persis — identifier sekuensial atau terprediksi membuat objek tetangga mudah ditemukan. Variasi uji: Putar ulang request detail milik akun uji A dengan sesi akun uji B dan tanpa sesi sama sekali; tukar identifier numerik ke nilai tetangga dan id rendah awal; bandingkan isi respons terhadap request pemilik sah sebagai kontrol — data akun lain yang kembali adalah sinyalnya.
- **Jalur — Ubah dan hapus objek (update profil/settings, delete):**Seharusnya: Setiap penulisan memverifikasi kepemilikan objek yang sama seperti pembacaan, dan perubahan email/profil sensitif meminta ulang kata sandi lama sebelum diterapkan. Pola yang sering terjadi: Kategori teknik terbesar di halaman IDOR bugbounty.wiki adalah update profil dan akun (266 teknik): identifier diganti lalu email diubah tanpa kata sandi lama, dan rantai dilanjutkan ke reset kata sandi untuk takeover penuh; handler hapus berkas/komentar/akun sering luput dari check yang ada di handler bacanya. Variasi uji: Tukar identifier pada request update profil akun uji ke milik akun uji lain, ubah emailnya ke alamat yang kamu kendalikan, lalu picu reset kata sandi dan amati apakah kata sandi akun lain bisa dipasang; ulangi pola tukar-identifier yang sama pada endpoint hapus dan catat state sebelum/sesudah sebagai pembanding.
- **Jalur — Sumber daya organisasi dan multi-tenant:**Seharusnya: Keanggotaan tenant diverifikasi per request dari sesi, dan identifier tenant internal (CorpID, SiteID, account_id) tidak pernah dipercaya dari input klien maupun bocoran respons lain. Pola yang sering terjadi: Kategori organisasi dan multi-tenant mencatat 259 teknik di halaman IDOR bugbounty.wiki: menukar parameter tenant membuka kunci API dan data billing organisasi lain, dan header Host domain tenant lain bisa membocorkan identifier internal yang kemudian dipakai di panggilan sendiri. Variasi uji: Ganti parameter tenant/organisasi pada request yang sama dengan nilai milik tenant uji lain; kirim request dengan Host domain tenant lain dan panen identifier internal dari responsnya, lalu pakai identifier itu di panggilan API biasa; kontrolnya adalah request yang sama dengan tenant sendiri.
- **Jalur — Sub-resource dan resolver bersarang (lampiran, media, field GraphQL):**Seharusnya: Pemeriksaan kepemilikan berlaku rekursif: objek induk terverifikasi bukan berarti turunannya bebas, dan setiap resolver GraphQL memeriksa objek yang ia kembalikan, bukan hanya query akarnya. Pola yang sering terjadi: Penanganan gambar dan media mencatat 128 teknik di halaman IDOR bugbounty.wiki: pola nama berkas sekuensial (id, username, timestamp) membuat media pengguna lain bisa ditebak, query refetch GraphQL pada halaman dashboard mengembalikan konfigurasi privat aliran pengguna lain saat variabel id-nya diganti, dan resolver bersarang lolos sementara query akarnya terlindungi. Variasi uji: Tangkap query atau mutasi GraphQL yang membawa argumen id dari lalu lintas normal, ganti variabelnya ke objek akun uji lain termasuk pada field bersarang; tebak identifier media tetangga dari pola nama berkas unggahanmu sendiri; tetapkan gambar profil ke id gambar pengguna lain lalu unggah gambar baru dan periksa apakah gambar mereka ikut terhapus.
- **Jalur — Panen dan enumerasi identifier:**Seharusnya: Identifier tidak menjadi satu-satunya rahasia: endpoint yang melayani objek tetap menuntut autentikasi dan otorisasi, dan respons tidak membedakan secara bocor antara objek yang ada dan yang tidak ada. Pola yang sering terjadi: Kategori enumerasi dan panen identifier mencatat 164 teknik di halaman IDOR bugbounty.wiki: endpoint registrasi dan detail yang bisa diakses tanpa login dengan id numerik berurutan, ObjectId MongoDB yang bisa dipersempit dari bagian timestamp dan counter-nya, dan respons fitur ganti email yang membedakan alamat terdaftar dari yang tidak. Variasi uji: Enumerasi identifier numerik dalam rentang kecil tanpa sesi dan dengan sesi akun lain; bandingkan kode status, panjang, dan pesan respons untuk identifier yang ada versus yang tidak ada; dekode identifier terenkode (base64), ubah nilai id di dalamnya, enkode ulang, dan kirim kembali; bila 403 muncul, variasikan metode HTTP, bentuk path (slash akhir, whitespace, segmen traversal), dan parameter tambahan sebelum menyimpulkan jalur ini tertutup.
- **Pola pertahanan (sudut auditor):**Menurut OWASP Insecure Direct Object Reference Prevention Cheat Sheet, kontrol yang benar-benar menggagalkan BOLA/IDOR adalah pemeriksaan akses per objek pada setiap percobaan akses: sebelum objek apa pun dibaca, diubah, dihapus, atau diekspor, server memverifikasi bahwa pengguna terautentikasi memang berhak atas objek spesifik itu, dan cara paling kokohnya adalah query yang sejak awal dibatasi ke dataset milik pemanggil (pola lookup ter-scope seperti findByIdAndOwnerId), bukan lookup global berdasarkan ID dari request lalu berharap pemeriksaan menyusul; identitas pengguna harus diturunkan dari sesi, bukan dari parameter yang dikirim klien, identifier acak/kompleks hanya pertahanan berlapis dan tidak pernah boleh menjadi kontrol utamanya, dan untuk objek yang keberadaannya sensitif respons terhadap objek yang tidak ada dan objek yang terlarang harus dibuat tidak dapat dibedakan. OWASP Authorization Cheat Sheet menambahkan fondasi arsitekturnya: deny by default lewat konfigurasi eksplisit (bukan default framework), validasi izin pada setiap request lewat filter/middleware global, least privilege horizontal maupun vertikal, preferensi model ABAC/ReBAC untuk keputusan tingkat objek yang halus, dan tinjauan berkala terhadap privilege creep; cheat sheet yang sama menegaskan lapisan deteksinya — tanpa pencatatan keputusan dan kegagalan otorisasi yang memadai, pelanggaran kontrol akses berjalan tanpa terdeteksi dan tanpa bisa diatribusikan, sehingga log otorisasi yang terstruktur, terpusat, dan terhubung ke pemantauan adalah kontrol detektif wajibnya. Dalam laporan, auditor membuktikan ada/tidaknya kontrol ini dengan uji dua akun (akun A mengakses objek akun B pada operasi read, create, update, delete, dan export/download — jalur ekspor dan endpoint latar adalah yang paling sering lolos), memeriksa apakah lookup di kode/hasil uji benar-benar ter-scope ke pemilik atau global, apakah respons membocorkan keberadaan objek, dan apakah penolakan akses tercatat; rekomendasi yang ditulis adalah pemeriksaan per objek di server pada semua jalur masuk, query ter-scope pemilik, deny by default, dan logging kegagalan otorisasi.

### 12. Otorisasi fungsi/properti & mass assignment
- **Permukaan:**API/GraphQL.
- **Bentuk umum:**fungsi admin tersedia untuk role biasa; field
  istimewa (role, saldo, status verifikasi) bisa ditulis lewat body;
  field sensitif dikembalikan ke role yang tak berhak; kebijakan
  berbeda antar-klien/versi API.
- **Severity:**Rendah–Kritis. Naik: perubahan role, finansial, atau
  akses massal. Perbedaan paritas saja, tanpa efek, bukan bug.
- **Bukti minimum:**matriks role × aksi/field, request/respons,
  bukti perubahan persisten bila mengklaim tulis.
- **Alur uji:**1) Dari dokumentasi/respons akun berprivilege, daftar
  field istimewa objek (role, is_admin, balance, verified, plan).
  2) Kirim request buat/ubah dari akun biasa dengan field-field itu
  disisipkan di body (termasuk bentuk bersarang dan array). 3) Baca
  ulang objek dari sesi bersih: apakah field berubah persisten?
  4) Panggil endpoint fungsi admin dengan sesi role biasa. 5) Ulangi
  di klien/versi API lain (mobile, v1 vs v2) — penegakan sering
  berbeda. 6) Susun matriks role × aksi/field sebagai bukti.
- **Tool:**ZAP, skrip Python untuk variasi payload, diff respons
  antar-role.
- **Contoh nyata:**pola korpus mass assignment klasik — field yang
  hanya tampil di respons admin ternyata bisa ditulis lewat request
  registrasi/update biasa; di wiki kelas ini menyatu di Broken access
  control (top $500k).
- **Pola terbukti (korpus):**Dari panduan lanjutan bugbounty.fyi: field yang diterima server tetapi tidak pernah dikirim form (role, organisation, price, verified) adalah bentuk mass assignment yang terbukti berulang; korpus BAC menempatkan penyalahgunaan peran/izin di kategori teknik terbesarnya.
- **Di sistem kita:**famili 2 + 13 (paritas lintas klien/versi).
- **Cara kerja seharusnya:**Server tidak pernah mengikat body request langsung ke objek domain; ia menerima DTO khusus yang hanya memuat field yang boleh ditulis oleh peran pemanggil untuk operasi tersebut (allowlist eksplisit per role dan per operasi — field yang boleh dibuat bisa berbeda dari yang boleh diubah). Field istimewa seperti role, isAdmin, saldo, status verifikasi, dan pemilik selalu ditetapkan server sendiri dari konteks sesi dan aturan bisnis, dan field tak dikenal idealnya ditolak, bukan diabaikan diam-diam. Menurut OWASP Cheat Sheet Series, blocklist saja rapuh karena field sensitif baru yang terlewat tetap bisa diikat, dan DTO/allowlist pun tidak menggantikan otorisasi atas objek dan operasi yang diminta.
- **Pola berhasil — yang dicari:**OWASP Cheat Sheet Series mencatat nama field istimewa tidak perlu akses kode sumber: nama field bisa dipanen dari respons GET akun berprivilege, dokumentasi/OpenAPI, dan pesan error, lalu disisipkan ke body create/update — termasuk bentuk bersarang dan array — dan dibaca ulang dari sesi bersih untuk membuktikan perubahan itu persisten (kasus klasik yang mereka kutip adalah insiden mass assignment GitHub 2012). Halaman broken access control bugbounty.wiki menambahkan sisi fungsinya: bandingkan metode sibling yang seharusnya berbagi pemeriksaan privilege lalu panggil yang tidak memeriksanya, dan tangkap request admin lalu putar ulang setelah akun diturunkan atau dicabut perannya untuk menguji izin basi yang masih diterima. Uji juga paritas antar klien dan versi API, karena penegakan field/role sering hanya ada di satu permukaan.
- **Jalur — Pembuatan objek (registrasi dan create):**Seharusnya: Request diikat ke DTO khusus operasi itu yang hanya memuat field yang boleh ditulis pemanggil; field istimewa (role, isAdmin, saldo, pemilik, status verifikasi) selalu ditetapkan server dari konteks sesi, dan menurut OWASP Cheat Sheet Series allowlist yang dipakai — bukan blocklist. Pola yang sering terjadi: Body request di-bind langsung ke objek domain sehingga field yang tidak pernah ditampilkan form ikut tertulis; OWASP Mass Assignment Cheat Sheet mencatat kasus GitHub 2012, di mana kunci publik bisa diunggah ke organisasi mana pun lewat binding yang sama, dan memperingatkan blocklist rapuh karena field sensitif baru yang terlewat tetap bisa diikat. Variasi uji: Panen nama field istimewa dari respons GET akun berprivilege, dokumentasi/OpenAPI, dan pesan error; sisipkan field itu ke body create dalam bentuk datar, bersarang, dan array; baca ulang objek dari sesi bersih untuk membuktikan perubahan itu persisten, dengan objek yang dibuat tanpa sisipan sebagai kontrol.
- **Jalur — Pembaruan objek (update profil dan settings):**Seharusnya: Allowlist update ditegakkan terpisah dari allowlist create karena field yang boleh diubah bisa lebih sempit dari yang boleh dibuat, dan field yang dikembalikan API ke role berprivilege tidak otomatis boleh ditulis role biasa. Pola yang sering terjadi: Penegakan hanya ada di satu operasi: field lolos di update padahal create-nya bersih, atau sebaliknya; field sensitif yang hanya tampil di respons admin ternyata bisa ditulis lewat request update biasa. Variasi uji: Jalankan daftar sisipan field yang sama pada endpoint update dan bandingkan hasilnya dengan endpoint create; coba field yang tidak muncul di form tetapi ada di model (status, saldo, verified, plan); amati perbedaan respons dan state terbaca ulang sesudahnya terhadap kontrol update tanpa sisipan.
- **Jalur — Pemanggilan fungsi istimewa (endpoint dan metode admin):**Seharusnya: Pemeriksaan privilege hidup di handler yang mengeksekusi aksi, di server, pada setiap metode — bukan hanya disembunyikan di antarmuka; metode sibling yang setara berbagi pemeriksaan yang sama. Pola yang sering terjadi: Pelajaran access control bugbounty.wiki menempatkan akar masalahnya pada check yang diterapkan tidak konsisten: satu handler lupa pemeriksaan admin yang ditegakkan metode sibling-nya, atau check hanya ada di lapisan antarmuka/proxy sementara operasi server berjalan tanpa konfirmasi izin pemanggil. Variasi uji: Panggil langsung request fungsi admin (URL dan metode persis dari lalu lintas akun berprivilege) dengan sesi role biasa dan tanpa sesi; bandingkan metode sibling yang sejenis satu per satu untuk menemukan yang tidak memeriksa; bila diblokir, variasikan bentuk path dan metode sebelum menyimpulkan.
- **Jalur — Replay sesudah pencabutan atau perubahan peran:**Seharusnya: Izin dibaca dari state live pada saat aksi dijalankan, bukan dari snapshot atau grant lama; pencabutan peran langsung membatalkan kemampuan yang sudah dikeluarkan sebelumnya. Pola yang sering terjadi: Izin basi tetap diterima setelah peran diturunkan atau dicabut; pelajaran access control bugbounty.wiki mencatat variasi permit lama yang aktif lagi begitu peran pemberi diberikan ulang tanpa persetujuan baru (terlihat di 7 laporan) dan rencana aksi yang dibangun dari snapshot cache sehingga pemilik registry yang sudah dicabut masih menerima otoritas dalam jendela cache. Variasi uji: Tangkap satu request berprivilege, lalu turunkan atau cabut peran akun itu, dan putar ulang request yang sama persis — amati apakah ia masih diterima; berikan ulang peran terkait dan periksa apakah izin lama hidup lagi tanpa persetujuan baru; bandingkan dengan request akun yang tidak pernah memegang peran itu sebagai kontrol.
- **Pola pertahanan (sudut auditor):**OWASP Mass Assignment Cheat Sheet menetapkan perbaikan arsitektural kelas ini: binding otomatis dari request ke objek entitas harus digantikan DTO (data transfer object) khusus per endpoint yang hanya memuat field yang memang boleh diubah pemanggil, atau allowlist eksplisit field yang boleh di-bind (misalnya setAllowedFields di Spring, $fillable di Laravel, atau pemilihan field aman secara eksplisit), karena blocklist seperti disallowedFields/$guarded bersifat rapuh — sesuai catatan cheat sheet tersebut yang mengutip CWE-915, satu field sensitif baru yang lupa didaftarkan akan langsung bisa di-bind, sedangkan allowlist menutupnya secara default; peninjauan binding wajib mencakup objek bersarang (nested object), bukan hanya field tingkat atas, dan nama field tidak bisa diandalkan sebagai rahasia karena dapat ditebak atau ditemukan dari respons API lain. Lapisan pendukungnya ditegaskan cheat sheet yang sama dan OWASP Authorization Cheat Sheet: DTO dan allowlist hanya membatasi properti yang bisa ditulis, dan tidak menggantikan otorisasi — server tetap harus memvalidasi izin atas objek dan operasi yang diminta pada setiap request dengan deny by default, sehingga field istimewa yang lolos binding pun tidak otomatis berarti hak atas objeknya. Dalam laporan, auditor membuktikan keadaan target dengan mengirim field tambahan yang tidak ada di antarmuka resmi (misalnya role, isAdmin, status verifikasi, harga, atau ownerId) pada endpoint create dan update — termasuk lewat objek bersarang — lalu memverifikasi apakah nilai itu tersimpan dan berlaku, membandingkan daftar field DTO/allowlist terhadap field sensitif entitas, dan memeriksa apakah endpoint update seketat endpoint create; rekomendasi yang ditulis adalah DTO allowlist per endpoint dan larangan binding langsung ke entitas, ditambah penolakan field tak dikenal bila framework mendukungnya.

## Katalog kelas 11

- **11 BOLA**(1.723, $1.500, top $50k) Rendah–Kritis. Bukti dua akun+
  kepemilikan+kebijakan+pasangan. Petakan ID traffic A→sesi B/anonim→
  403 lanjut metode/path/dekode ID→prioritas update profil, hapus,
  order/invoice. Famili 1.

## Katalog kelas 12

- **12 Fungsi/properti & mass assignment**Rendah–Kritis, paritas tanpa
  efek bukan bug. Matriks role×aksi/field+persisten. Field istimewa
  dari respons→sisip create/update→baca sesi bersih→fungsi admin sesi
  biasa→klien/versi lain. Famili 2+13.
