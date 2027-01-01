# Validasi

## Validasi — Rangkai & revisit

Untuk setiap temuan kecil, tanya: "ini membuka apa?" Simpan **daftar
revisit**: laporan lama × teknik baru; permukaan yang sama dicek ulang
setiap ada bypass/teknik baru atau diff Discovery berubah. Untuk Web3:
rangkai antar-area — kandidat sering lahir di sambungan dua area
(lead lintas-area diserahkan eksplisit ke pass area tetangga, bukan
diabaikan).

**Register lead kanonik (satu per workspace engagement):**semua lead
dicatat dalam satu tabel (di TEMUAN.md atau LEADS.md) dengan **kunci
kanonik**= target ternormalisasi + kelas/famili + metode + kata-kunci
root cause. Normalisasi target: URL tanpa fragment, port default
dilipat, segmen dot dinormalkan; untuk Web3: alamat kontrak + nama
fungsi. Koordinator memeriksa register **sebelum**men-dispatch pass
area — lead yang kuncinya sudah ada berstatus `duplikat-lead` dan
menunjuk entri yang sudah ada, bukan diperiksa ulang oleh agen area
lain dengan nama berbeda. Lead yang kelasnya belum bisa dipetakan
tidak dibuang: dicatat sebagai observasi tak-tertugaskan sampai ada
pass yang mengklaimnya. Dedup dengan ini terjadi di pintu masuk lead,
bukan hanya di gerbang temuan (Gate 8, Validasi).

**Format handoff mini (tetap) untuk penyerahan lead lintas-area:**
`target (kunci kanonik) | kelas/famili | area asal → area tujuan |
mekanisme satu kalimat | ref artefak/bukti | status + timebox`.
Handoff ditulis ke register, bukan hanya sebagai prosa di laporan
area — laporan area boleh menarasikannya, register yang menjadi
catatan kanoniknya. (Pola dari AgntX-Hunter/BP5,
pass 2 — pola saja.)

**Revisit berbasis diff snapshot :**untuk target
yang sudah pernah dihunt, pertanyaan revisit bukan "apa yang ada?"
melainkan "apa yang berubah sejak snapshot terakhir?" Simpan
snapshot permukaan per target (untuk Web3: pin + daftar aset —
praktik yang sudah kita jalankan sebagai delta hunt; untuk Web2:
manifest recon — host, endpoint berperingkat, tumpukan teknologi,
kode status per path). Pada kunjungan ulang, diff dua snapshot dan
triase selisihnya termurah-sinyal-dulu: **secret baru ter-flag**
(verifikasi segera, sensitif waktu), **balik kode status pada path
yang sama**(403/401 → 200 = regresi perbaikan orang lain atau
gerbang yang dibuka — sinyal tertinggi; uji ulang path persis itu
lebih dulu), **host/endpoint baru**(permukaan yang belum pernah
diuji siapa pun — masuk pass area tanpa mengulang permukaan lama),
**drift tumpukan teknologi**(stack baru bisa mengaktifkan famili/
modul yang sebelumnya tidak berlaku), dan aset yang hilang (sinyal
dekomisioning — catat, jangan kejar). Diff nol-sinyal berarti target
belum bergerak: jangan hunt ulang buta — pindah target atau lebarkan
recon sebelum snapshot berikutnya. Untuk program continuous/retainer,
diff ini berjalan berkala; untuk target sekali-hunt, jalankan sebelum
sesi kedua. Diff-nya perbandingan mekanis dua snapshot, bukan
penilaian model — reviewer hanya memutuskan tindak lanjutnya.

### Revisit codebase yang sama sebagai strategi utama

Aturan kandidat (riset katalog; gerbang promosi
Radar berlaku) yang **menaikkan status revisit**: daftar
revisit dan diff snapshot di atas selama ini antrean sisa
Validasi; sejak aturan ini, **setiap hunt — kena kandidat
maupun kosong — menutup dengan menjadwalkan diff-revisit
codebase yang sama sebagai entri antrean primer**, setara
prioritasnya dengan target baru, bukan pekerjaan sisa bila
waktu luang. Yang dijadwalkan adalah diff-nya (pin/snapshot
berikutnya, perubahan scope, teknik baru sejak kunjungan
terakhir), dan dossier mencatat tanggal revisit berikutnya
sejak hunt pertama ditutup. Alasannya ekonomis: penguasaan
codebase adalah aset yang sudah dibayar hunt pertama;
meninggalkannya sesudah satu kunjungan membuang aset itu,
sementara hunter berbayar memanen codebase yang sama
berulang kali. Basis bukti: pwning.eth mengirim dua Critical
ke ekosistem Frontier berselang ±satu bulan dari penguasaan
yang sama; pola regression-hunting yang ditambang dari
katalog referensi menunjuk arah yang sama. **Uji lapangan:**
promosi menuntut ≥2 siklus revisit terjadwal yang benar-benar
dijalankan pada tanggalnya dan setidaknya satu menghasilkan
kandidat tervalidasi atau penutupan tertulis berbasis diff
(bukan kunjungan ulang buta); revisit yang berulang kali
nol-diff dicatat sebagai sinyal menurunkan frekuensi target
itu, bukan sebagai kegagalan aturan.

**Dua pass recall bernama (pola Krait;
pola):**sesudah pass utama pada satu program, dua pass
penangkap-sisa yang berbeda sifatnya wajib dicoba sebelum vonis
nol atau penutupan: (i) **rescan luas**— pass kedua yang diberi
tahu seluruh temuan pass pertama sebagai exclusion list dan
berburu hanya yang belum tercatat; (ii) **pass per-kontrak/
klaster**— satu area atau klaster kontrak diisolasi penuh per
pass untuk melawan dilusi perhatian pada codebase besar.
Keduanya tetap melewati gerbang yang sama; pass recall tidak
punya jalur temuan sendiri, dan hasil tiap pass dicatat di
dossier (selaras loop persistensi aturan berdiri Uji dalam).

**Pass eskalasi independen pra-gerbang (mengikat untuk kandidat yang
akan masuk Validasi):**sebelum Gerbang Validasi, satu pass read-only
terpisah dari penemu awalnya mencari eskalasi dampak yang terlewat —
menghapus prakondisi, memperluas cakupan objek/tenant/aktor, rantai
baca-ke-tulis, jalur sesi/token/persistensi, mengurangi interaksi
korban, permukaan saudara yang masih in-scope, dan lebar dampak.
Pass ini tidak mengubah laporan/PoC kandidat; ia hanya menulis
penilaian terpisah berisi sudut yang diuji dengan status
**terbukti / terbantah / terblokir / tidak diuji**, bukti tiap sudut,
dan rekomendasi delta hanya bila hasil terbukti material menaikkan
severity, dampak, eksploitasi, cakupan, prakondisi, reproduksibilitas,
atau memperjelas batas penting. Sudut teoretis ditandai belum
terbukti; kebaruan saja bukan nilai. Severity yang dinilai adalah
maksimum yang **terdemonstrasi**, bukan plafon hipotetis. Pengujian
tetap di akun/objek canary sendiri dan fork lokal, non-destruktif,
state dipulihkan sesudahnya. Hasil pass ini masukan ke Validasi —
gerbang yang memutuskan, bukan pass eskalasi.

### Variant analysis yang disiplin (Validasi/5)
Sesudah satu temuan atau pola berbahaya terbukti, cari variannya secara disiplin, bukan acak: mulai pola eksak (fungsi, sink, dan penjaga yang sama), lalu generalisasi satu elemen pada satu waktu (pemanggil lain, aset lain, chain lain, versi lain). Berhenti saat hasil mulai didominasi noise — patokan praktisnya separuh hasil tidak relevan — dan catat pola yang gagal beserta alasannya, supaya sapuan berikutnya tidak mengulang jalan buntu yang sama. Differential review commit segar berjalan seiring: diff terbaru dibaca sebagai permukaan varian pertama.


## Validasi — Gerbang Validasi (klaim belum temuan sebelum lolos semua)

1. Bisa direproduksi dari sesi bersih, langkah bernomor?
2. Di dalam scope tertulis + pin yang benar, tanpa melanggar aturan
   engagement?
3. **Tidak ada di daftar jangan-lapor**(design choice terdokumentasi,
   known issues, audit terdahulu) — dicek tertulis, bukan ingatan.
4. Dampak **terbukti dan terkuantifikasi**(dana/record/tenant berisiko,
   dengan angka terukur di badan bukti — preseden pemenang: "1 wei
   dibelanjakan dari 1 ETH, 0,999… WETH terjebak"), hanya di akun
   sendiri/fork lokal, harm minimal.
5. Grading dua sumbu tertulis (Impact × Likelihood + plafon firma) dan
   root cause disebut dalam satu kalimat — bila root cause-nya sama
   dengan kandidat lain, itu SATU temuan berisi semua instans.
   Kandidat yang lolos tetapi dampaknya bergantung pada peran
   semi-trusted **diturunkan satu tingkat dengan catatan
   tertulis**, bukan dibunuh diam-diam (pola Krait).
6. PoC memenuhi standar arena: kode runnable di fork lokal untuk Web3
   (bukan screenshot/pseudocode); PoC mendemonstrasikan **impact yang
   diklaim**secara end-to-end dengan angka terukur di output (bukan
   mekanisme saja — lihat Standar PoC Immunefi di bawah); PoC yang tidak
   kompilasi = tidak valid untuk semua orang (Cantina).
7. Sudah cek duplikat (disclosed/hacktivity program, per root cause)
   tepat sebelum mengirim?
8. **WAJIB — cek tracker repo target itu sendiri**: sebelum validasi dinyatakan lolos, cari nama fungsi dan
   topik temuan di GitHub repo target — issue terbuka DAN tertutup, PR
   terbuka DAN tertutup, dan commit sejak pin (terutama commit yang
   menyentuh file terkait). Dedup dari laporan audit terbitan saja TIDAK
   cukup: tim proyek sering men-track temuan mereka sendiri secara
   publik di issue repo. Pelajaran berbayar (BOB di Remedy, 2026-11-27):
   separuh scope bitcoin-spv sudah dilaporkan tim BOB sendiri di issue
   #13/#15 (Jul–Agu 2026); A3-01 ditutup "spam" karena menduplikasi
   issue #13 mereka, dan A3-02/A3-03 mati di #15. Temuan yang
   mekanismenya sudah muncul di tracker proyek = duplikat dikenal —
   bunuh sebelum paket dibangun. Bila target tidak punya repo publik
   (sumber dari explorer terverifikasi), catat itu dan bersandar pada
   dedup audit resminya.
9. **WAJIB — Gate 9: cek deprecation versi rumah temuan**: sebelum validasi dinyatakan lolos, verifikasi
   bahwa kontrak/versi persis tempat temuan itu hidup **belum
   deprecated**, menurut sumber proyek sendiri (docs, pengumuman,
   changelog, pemberitahuan repo, panduan migrasi — status yang
   dicatat di dossier Scope). Deployed dan berdana **bukan**bukti
   versi itu masih dirawat. Temuan yang rumah versinya deprecated
   **dibunuh sebelum paket dibangun**— satu-satunya pengecualian:
   listing program itu sendiri secara eksplisit tetap memasukkan
   versi deprecated tersebut ke scope DAN merawatnya untuk keperluan
   bounty; dalam kasus itu temuan boleh lanjut hanya dengan status
   deprecation diungkapkan terbuka di laporan dan grading dibatasi
   karenanya. Listing program tetap otoritas tunggal (aturan fokus
   platform). Pelajaran berbayar (Beefy di Immunefi, 2026-11-28):
   B6-01 (laporan #101822) ditutup "spam" oleh Beefy dengan alasan
   "VaultV6 has been deprecated for over two years" — padahal pagi
   yang sama `retireStrat` masih revert on-chain dan dana masih
   ter-deploy; kebenaran teknis tidak menyelamatkan laporan yang
   rumah versinya sudah mati. Pelajaran saudaranya: BOB A3-01 /
   Gate 8 — keduanya penutupan spam di tanah yang sudah
   diketahui/tidak-live. Dan bila deprecation baru diketahui
   **setelah**submisi, catat di record temuan — jangan pernah
   disembunyikan.
10. **WAJIB — Gate 8X: cek prior-art ekosistem publik**(EchoTrace
   Jalur A): sebelum validasi dinyatakan lolos, refresh pencarian
   prior-art di seluruh ekosistem hunter publik (disclosure
   aggregator, putusan venue, laporan audit + remediasi, fork/gist
   publik) dan bandingkan **sidik root-cause**temuan ini — kelas
   bug, aktor, aset, prakondisi, invarian, kelas dampak — dengan
   setiap entry kanonis di Peta Prior-Art dossier. Root cause yang
   sama yang sudah terbit publik diperlakukan persis seperti
   duplikat tracker di Gate 8: bunuh sebelum paket dibangun di venue
   ketat; perlakukan menurut matriks venue di Modul EchoTrace untuk
   venue grouping/cadangan. "Tidak ditemukan" dicatat sebagai hasil
   pencarian bertanggal, bukan sebagai bukti novelty. Gate ini
   memformalkan butir 7 dengan metode sidik dan kewajiban refresh —
   disclosure yang lahir di tengah hunt mengubah kelayakan, bukan
   analisis teknisnya.
11. **WAJIB — Gate 10: cek versi rilis terkini yang beredar**
    (pelajaran Windscribe W-1, 2026-12-18/19): sebelum validasi
    dinyatakan lolos — dan **sekali lagi tepat sebelum submit**bila
    paket sempat mengendap — identifikasi versi yang benar-benar
    beredar saat itu dari kanal distribusi resmi target (listing
    store ekstensi/aplikasi: Chrome Web Store, Edge Add-ons, AMO,
    App Store, Play Store; halaman rilis resmi; registry paket
    `latest`; implementasi kontrak yang ter-deploy; build situs
    live), lalu bandingkan dengan pin/versi source yang diaudit.
    Repo publik yang tertinggal dari store **bukan**bukti versi
    terkini masih rentan. Bila versi beredar lebih baru dari yang
    diaudit: inspeksi artefak rilis resminya (paket store, binary,
    bundle) atau diff titik mekanismenya, dan validasi ulang
    temuan terhadap versi itu. Sudah diperbaiki di versi beredar
    sebelum laporan masuk = duplikat/sudah diketahui — bunuh
    sebelum paket dibangun, jangan submit sebagai temuan baru.
    Artefak rilis tidak bisa diinspeksi = vonisnya **belum
    terverifikasi**, bukan valid; nyatakan begitu ke operator dan
    jangan paketkan sebagai tervalidasi sampai terinspeksi atau
    operator eksplisit menerima risikonya dengan tahu status itu.
    Catat di dossier/paket: versi beredar, tanggal rilis, kanal,
    tanggal cek, dan hash/manifest artefak bila diinspeksi.
    Pelajaran berbayar (Windscribe W-1): audit memvalidasi source
    GitHub 4.3.1 (handler `onAuthRequired` mengirim kredensial
    proxy ke challenger 407 mana pun tanpa verifikasi host),
    padahal 4.3.2 sudah rilis di store 11 Des 2026 dengan
    verifikasi `isProxy` + allowlist host persis di titik itu;
    laporan terkirim 18 Des, dibalas "sudah diperbaiki di 4.3.2"
    tanpa reward, dan inspeksi paket resmi Edge sesudahnya
    membuktikan klaim mereka benar. Kebenaran mekanisme di versi
    lama tidak menyelamatkan laporan yang sudah fixed di versi
    beredar. Saudara Gate 8 (sudah dilaporkan) dan Gate 9 (versi
    rumah sudah deprecated): ketiganya tanah yang sudah
    diketahui/tidak-live.
12. Lolos **protokol dua-agen**di bawah.

**Pernyataan potensi kehilangan dana — WAJIB di setiap putusan temuan**
: setiap ringkasan temuan yang disampaikan
ke operator dan setiap seksi Impact di paket submisi (semua platform)
WAJIB menyatakan secara eksplisit apakah temuan itu bisa berdampak
pada kehilangan dana atau tidak, beserta dasarnya, dalam salah satu
dari tiga kelas: (a) **langsung**— ada jalur terbukti menguras/
memindahkan dana pihak lain; (b) **tidak langsung**— melemahkan
fondasi keamanan (mis. integritas relay/oracle) yang bisa menjadi
anak tangga menuju kehilangan dana, tanpa jalur pencurian terbukti
ujung-ke-ujung; (c) **tidak ada**— dampaknya integritas/konsistensi/
ketersediaan saja, dan jalur produksinya terbukti tak terpengaruh
atau tak ada dana live di belakang kode in-scope. Kelas tidak boleh
melampaui yang dibuktikan PoC: mekanisme yang hanya melemahkan
keamanan tidak pernah ditulis sebagai kehilangan dana.

**Konvergensi duplikat-diri — cek terhadap temuan kita sendiri
(mengikat, pendamping Gate 8):**sebelum paket dibangun, kandidat
dibandingkan terhadap semua temuan kita sendiri di program yang sama —
yang sudah terkirim maupun kandidat lain yang lolos gerbang dalam
putaran yang sama. Yang dibandingkan identitas kerentanannya, bukan
kemiripan tulisan: perilaku cacat di bawahnya, komponen dan batas
kepercayaan, endpoint/fungsi dan operasi, kegagalan autentikasi/
otorisasi, primitif eksploitasi dan prakondisi penyerang, dampak
terbukti, dan apakah remediasi yang sama memperbaiki keduanya. CWE,
judul, severity, atau bahasa dampak yang sama saja tidak cukup;
endpoint berbeda tetap bisa duplikat bila kontrol dan perbaikannya
sama, dan endpoint mirip bukan duplikat bila batas kepercayaan atau
perbaikannya berbeda. Putusannya tiga: **kemungkinan besar duplikat**,
**mungkin duplikat**(ketidakpastian selalu masuk sini, tidak pernah
dianggap bersih), atau **bukan duplikat**hanya bila setiap kandidat
pembanding sudah dicek dan perbedaan materialnya terbukti. Bila
duplikat tetapi kandidat ini membawa fakta terbukti yang belum ada di
temuan kanonis dan material memperkuatnya — severity, dampak,
cakupan, cara penyerang mencapai, reproduksibilitas, atau batas
klaim — fakta itu digabungkan ke temuan kanonis dan kandidat ini
tidak dikirim terpisah. Regresi sesudah perbaikan lama bukan hasil
bersih biasa: tandai minimal mungkin duplikat dan jelaskan bukti
regresinya.

Satu saja gagal → itu dugaan, bukan temuan. Output scanner/statik/fuzzer
selalu hanya *lead*; gerbang inilah yang mengubah lead menjadi klaim.

**Protokol dua-agen investigator/reviewer (dari lab101; ini bentuk
formal dari pass QA kita)**: investigator menemukan kode/perilaku rentan
dan membangun PoC yang berjalan — tidak pernah inferensi baca-sumber
saja; setiap klaim "X terjadi" harus pernah dijalankan dan diamati,
dengan perintah persis + output persis, dan pemisahan eksplisit antara
*yang terbukti lewat eksekusi* dan *yang masih teori*. Reviewer
independen **tidak memercayai transkrip investigator**: membaca ulang
kode terkait sendiri, menjalankan ulang langkah PoC yang menentukan
secara independen (hasil berbeda = dinyatakan, bukan ditutupi), memeriksa
prior art/duplikat dan ketepatan CWE/severity dari laporan sejenis yang
diterima, lalu memberi putusan blak-blakan — **kirim / kirim dengan
perubahan / jangan kirim**— dengan alasan kedua sisi kelayakannya.
Tidak ada temuan yang berangkat atas keyakinan investigator saja;
severity tidak pernah melampaui yang terbukti (payload penanda jinak
sah, tapi mengklaim plafon dampak menuntut pembuktian atau label
"belum terbukti").

**Artefak run reviewer terpisah (mengikat):**investigator dan
reviewer menulis log run masing-masing dengan nama/id sendiri di
`evidence/` (investigator `run-<x>.log`, reviewer `verify-<y>.log`).
Putusan reviewer **tidak boleh mengutip log investigator sebagai
bukti reproduksinya**— reproduksinya adalah run-nya sendiri, dan
artefak bukti yang identik byte-per-byte dengan bukti primer bukan
reproduksi independen. Kedua id run dicatat di blok FACTS temuan
(penutup Validasi). (Pola dari AgntX-Hunter/BP5,
pass 2 — pola saja.)

**Dua jalur verifikasi false-positive (pola Trail of Bits
`fp-check`; pola):**protokol dua-agen
di atas berjalan dalam dua kedalaman. Kandidat satu komponen yang
mekanismenya jelas cukup **jalur standar**(checklist linear
gerbang ini). Kandidat lintas-komponen, logika bisnis, atau tanpa
spek tertulis wajib **jalur dalam**: sub-fase paralel data-flow,
exploitability, dan impact, ditambah devil's advocate tertulis
yang secara eksplisit mencoba membunuh kandidat sebelum vonis —
vonis TRUE/FALSE POSITIVE-nya berdokumen di artefak reviewer.
Jalur dalam melengkapi gerbang firma di atas, tidak menggantinya.

### Gerbang kualifikasi harness fuzz (tervalidasi teknis)

Mengikat **semua**kampanye invariant/stateful (Foundry, Echidna,
Medusa): yang diukur bukan jumlah panggilan yang dieksekusi, tetapi
**kegagalan apa yang bisa dideteksi kampanye itu**. Kampanye yang
panjang bisa berputar selamanya di state dangkal yang sama —
sebelum skala (run/depth) dinaikkan, harness WAJIB lolos kualifikasi
berikut, dan hasil kualifikasinya dicatat di `evidence/`:

1. **Counter milestone state bermakna:**kampanye membuktikan ia
   mencapai state yang penting bagi jaminan — liabilitas
   outstanding > 0, posisi aktor yang tumpang tindih, satu transisi
   lifecycle yang tuntas (deposit → akumulasi → keluar/settle),
   state pemulihan. Milestone yang tak pernah tercapai = kampanye
   belum menguji jaminan itu, berapa pun call count-nya.
2. **Anti-vakuitas:**hitung evaluasi invariant **dengan prasyarat
   terpenuhi**, bukan total evaluasi. Asersi kondisional yang
   prasyaratnya tidak pernah terjadi adalah lolos-palsu; invariant
   yang memeriksa hanya pertidaksamaan termudah sistem, atau yang
   oracle-nya meminjam helper implementasi yang dicek, ditolak
   (akarnya sama dengan cek reviewer di Modul Critical Safety Case).
3. **Pasangan fixture diskriminan (dari seed yang sama):**fixture
   lokal yang **sengaja dicacatkan**pada jaminan yang diuji WAJIB
   membuat invariant gagal dan menunjukkan state pelanggarnya;
   fixture baik WAJIB lulus. Harness yang tidak bisa membedakan
   keduanya tidak memberi bukti apa pun tentang target.
4. **Breakdown per aksi & fase:**catat percobaan vs sukses per
   selector dan per fase lifecycle, termasuk rincian revert.
   Dominasi panggilan invalid acak atau handler yang hanya membangun
   happy path sama-sama cacat desain; setiap prasyarat ekstra di
   handler adalah asumsi uji dan dicatat sebagai asumsi.
5. **Aktor terpisah peran:**peran setup tidak merangkap pengguna;
   aktor uji membawa saldo, klaim yang sudah ada, dan riwayat yang
   berbeda-beda, dan hak tiap aktor ditegaskan tanpa meminjam
   otoritas fixture setup.
6. **Korpus persisten bertanda state:**mulai dari fixture
   deterministik untuk state lifecycle yang berbeda-beda (bukan
   selalu dari state kosong), simpan kasus regresi yang
   diminimalkan, dan tandai entri korpus menurut **state atau batas
   yang dicapainya**, bukan hanya branch coverage.
7. **Aturan skala — TERAKHIR:**naikkan **depth**bila trace
   terpotong sebelum milestone yang dikenal; naikkan **breadth**
   bila milestone tercapai tetapi kombinasi state sempit. Bila
   keduanya tidak memperbaiki cakupan milestone atau sensitivitas
   properti, ubah model atau handler — bukan menambah komputasi.

**Catatan lapangan forge 1.10 (mengikat — bukti lapangan hunt Onyx):**kampanye invariant BridgeLock sesi itu awalnya
**lulus secara vakum untuk kontrak baik DAN fixture rusak
sekaligus**; tidak ada invariant yang benar-benar teruji. Dua cacat
harness penyebabnya, dan keduanya hanya tertangkap oleh syarat
milestone (butir 1) dan pasangan fixture diskriminan (butir 3):

- **Targeting sudah berubah:**cheatcode lama `targetContract` /
  `excludeContract` **sudah tidak ada**di forge 1.10 — mekanisme
  yang bekerja adalah override `targetContracts` di kontrak tes.
  Tanpa targeting yang benar, fuzz memanggil kontrak sembarang dan
  mengotori ghost state; kampanye bisa "lulus" tanpa pernah
  menyentuh jalur yang diuji.
- **`vm.prank` + payable menarik value dari akun yang di-prank:**
  di forge versi ini, panggilan payable setelah `vm.prank` dibayar
  dari saldo akun yang di-prank, bukan dari handler. Deal **semua
  aktor**, bukan hanya handler — kalau tidak, deposit bisa
  diam-diam vakum dan invariant lulus tanpa menguji apa pun.

Kualifikasi ini juga yang membuat hasil kampanye bisa dikutip di
gerbang ini: klaim "invariant X diuji" hanya sah bila milestone,
hitungan prasyarat-terpenuhi, dan hasil pasangan fixture-nya ada.

(Gerbang dari analisa berbayar atas skill ini.
Status: **tervalidasi teknis**per pemisahan Radar — bukti lapangan
hunt Onyx: dari seed yang sama (424242), fixture rusak
(cek replay dicabut) **gagal**di properti release-once I0,
sementara kontrak pin BridgeLock **lulus**I0/I1/I2 (128 run ×
kedalaman 48, 6.144 panggilan) dengan milestone terbukti tercapai.
Validasi eksternal (outcome venue) tetap tertunda; gerbang promosi
Radar jalur eksternal berlaku seperti biasa.)

### Tingkat validasi bernama — jalur Web/manual

Pola dari AgntX-Hunter (BP5, MIT) setelah inspeksi
— pola saja, tidak ada kode atau file yang diambil. Untuk Web3,
standar emasnya tetap satu: PoC runnable di fork yang membuktikan bug
DAN impact ujung-ke-ujung (Standar PoC Immunefi di bawah). Untuk
temuan Web/manual — yang sering tidak punya fork — putusan validasi
memakai dua nama tingkat berikut, dan **tingkatnya selalu disebut
tertulis**di ringkasan temuan dan di paket:

- **`poc_verified`**— dampak dibuktikan terhadap sumber daya canary
  sekali pakai yang kita kendalikan sendiri (akun uji kedua kita,
  objek canary yang kita tanam), lengkap dengan **kontrol negatif**:
  permintaan kontrol yang sama, tanpa unsur cacatnya, tidak
  menghasilkan dampak. Tingkat terkuat di jalur Web.

**Jalur sisi-klien menuju `poc_verified` (XSS DOM/tersimpan):**untuk
bug yang hidupnya di browser, padanan objek canary-nya adalah
**payload penanda**: muatan berisi penanda unik per pengujian,
ditanam di halaman/akun/objek uji milik kita sendiri, dijalankan di
konteks browser sungguhan, dan diamati penandanya **menyala**—
dialog terpicu, sink yang teramati tereksekusi, atau penanda hadir di
DOM karena dijalankan. Kontrol negatifnya berlaku sama: input jinak
pada titik injeksi yang sama tidak menyalakan penanda. **Refleksi
bukan eksekusi**: payload yang terpantul di HTML tanpa menyala —
terhalang CSP, lolos sebagai teks karena auto-escaping, atau sink tak
pernah tercapai — tetap lead, atau maksimal `replay_stable` bila
kontrak baselinenya terpenuhi; tidak pernah `poc_verified`. Aturan
otomasi program tetap memerintah jalur ini: di program manual-only
(preseden Basecamp) konfirmasinya dilakukan manual di browser; di
program yang mengizinkan otomasi, rute lokalnya adalah browser
sungguhan lewat agent-browser (sudah terpasang) terhadap aset uji
kita sendiri. (Pola dari Agentic-Bug-Hunter
setelah inspeksi — pola saja, tidak ada kode yang diambil; paketnya
sendiri vonis jangan-instal, lihat buletin Sumber di kepala skill.)
- **`replay_stable`**— request persis yang tercatat diputar ulang
  secara independen dan efeknya teramati lagi terhadap **baseline
  kontrol**(request pembanding yang hanya berbeda pada unsur
  cacatnya). Tingkat ini membuktikan efeknya nyata dan stabil, tetapi
  **secara eksplisit bukan**bukti keberhasilan exploit semantik:
  tanda respons yang sama terulang tidak sama dengan dampak yang
  diklaim benar-benar terjadi.

Aturan mengikat: **klaim impact tidak boleh melampaui tingkatnya**—
temuan `replay_stable` tidak ditulis seolah `poc_verified`, dan
observasi mekanisme tanpa kedua tingkat itu tetap lead. Kedua tingkat
tidak menyetujui apa pun sendiri; keduanya masukan ke Gerbang
Validasi dan protokol dua-agen di atas. Pemetaan ke pernyataan
kehilangan dana wajib: di jalur Web, `poc_verified` adalah
satu-satunya dasar menulis kelas **langsung**; `replay_stable`
menopang maksimal **tidak langsung**sampai dampak ujung-ke-ujungnya
dibuktikan; tanpa tingkat, kelasnya **tidak ada**atau statusnya
tetap lead.

**Kontrak baseline untuk `replay_stable` (syarat gerbang, bukan
sekadar label):**tingkat replay hanya sah bila pada saat penilaian
sudah ada **≥2 tangkapan nyata per sisi**— target dan baseline — dan
tangkapan dalam tiap pasangan **saling konsisten**(status + isi
setara). **Baseline = origin+path yang sama**dengan target, berbeda
hanya pada variabel terkontrol (query / unsur cacatnya); **tanda
target wajib berbeda dari baseline**; tangkapan yang terpotong atau
tidak stabil membatalkan kelayakan tingkat ini — endpoint naik ke
jalur canary (`poc_verified`) atau tetap lead. Tangkapan selalu
respons nyata yang diamati, tidak pernah JSON karangan penulis.

**Kontrak run kontrol untuk PoC fork (padanan Web3):**setiap PoC
fork yang diklaim membuktikan impact wajib disertai **run kontrol**
yang tercatat di samping run eksploitasinya — varian jinak/tertambal
(atau skenario yang sama tanpa unsur cacatnya) pada fork dan blok
yang sama, menunjukkan dampaknya **tidak**terjadi. Run eksploitasi
tanpa run kontrol yang lolos adalah bukti setengah dan tidak menutup
gerbang. (Pola dari AgntX-Hunter/BP5, pass 2 —
pola saja.)

### Konvensi antrean validasi (engagement multi-kandidat)

Setiap kandidat tercatat di EXECUTION-PLAN dengan status: **antre /
berjalan / berakhir-<verdict> / blocked-<alasan>**. Aturan mengikat:

- **Maks 3 percobaan eksekusi per kandidat**, tanpa reset diam-diam;
  percobaan berikutnya menuntut bukti atau pendekatan baru yang
  dicatat (selaras Batasan #4).
- **Anti-jalan-pintas:**kandidat yang verifikasi independennya masih
  *berjalan* tidak boleh berstatus siap-kirim — statusnya "menunggu
  verifikasi" sampai run saudaranya berakhir, titik. (Pelajaran
  lapangan: sintesis Optimism sempat ditulis selagi satu batch K1
  masih in-flight.)
- **Scope/pin berubah di tengah jalan:**kandidat di-baseline ulang
  terhadap snapshot scope baru, atau dibunuh secara eksplisit dengan
  alasan tertulis — tidak pernah divalidasi diam-diam di bawah scope
  baru. Blok FACTS mencatat snapshot scope mana yang memvalidasinya.
- **Pass gagal/terhenti tidak di-retry buta:**pass yang meninggalkan
  jejak eksekusi direkonsiliasi dulu dari artefaknya oleh agen
  penerus; pass tanpa jejak apa pun boleh di-dispatch ulang bersih.
- Urutan pengerjaan **FIFO menurut urutan penemuan**, kecuali
  koordinator mencatat alasan prioritas di EXECUTION-PLAN.
- Packaging Laporan hanya boleh mulai untuk kandidat berstatus
  **berakhir**.

(Pola dari AgntX-Hunter/BP5, pass 2 — pola saja.)

### Standar PoC Immunefi

Sumber: Immunefi *Proof of Concept (PoC) Guidelines and Rules* + *Web3
PoC guidelines* + *Bug Report Template* (immunefisupport.zendesk.com).

- **Definisi:**kode runnable yang mendemonstrasikan bug **dan**
  impact-nya nyata, tanpa mengeksploitasi lingkungan live. PoC wajib di
  hampir semua program; syarat per-severity dicek di halaman program
  (kata "PoC" + tabel severity).
- **Fork mainnet lokal (Foundry/Hardhat) — selalu.**Unit test murni
  **tidak diterima**; lapisan de novo/mock hanya pendukung, lapisan fork
  atas state live adalah buktinya.
- Bukan screenshot kode, bukan pseudocode, bukan daftar langkah
  (langkah-langkah sah di badan laporan, tidak pernah sebagai PoC).
  Framework/bahasa bebas.
- Sebutkan **semua**dependensi, file konfigurasi, variabel lingkungan,
  dan syarat jalan lain — triager harus berhasil dalam sekali coba.
- **Print statement/komentar wajib**di tiap langkah serangan,
  menampilkan informasi relevan (dana dicuri/beku, saldo
  sebelum/sesudah). FAQ resmi: PoC yang berjalan pun bisa ditolak bila
  ini absen.
- PoC mendemonstrasikan **impact yang diklaim sampai tuntas**— rantai
  end-to-end dieksekusi, angka dampak terukur dari output PoC.
  Demonstrasi mekanisme saja = PoC parsial, dan **submit PoC
  parsial/inkomplit dilarang**.
- **Aturan keras (pelanggaran ≈ ban permanen):**jangan pernah test di
  mainnet/testnet publik; PoC DoS hanya dengan izin proyek via Dashboard
  lebih dulu; menolak memberi info tambahan saat proyek meminta
  verifikasi = PoC invalid.
- Template resmi: `immunefi-team/forge-poc-templates`; contoh PoC
  unggulan resmi: `immunefi-team/polygon-transferwithsig`.
- **Aturan form (Bug Report Template):**isi setiap seksi di field-nya
  sendiri — jangan tumpuk di Bug Description; PoC di field PoC, kalau
  tidak laporan bisa tidak dieskalasi. **Jangan tulis custom impact —
  pilih dari daftar Impacts program. Jangan tulis custom asset — pilih
  dari daftar Assets program.**Judul memuat kelas kerentanan +
  dampaknya.
- **Pelajaran G2-01 (GammaSwap, ditutup 24 Nov 2026):**PoC kami lolos
  semua standar teknis (fork + de novo 3/3, dependensi terdokumentasi,
  log bernama), tetapi laporan ditutup di gerbang scope **tanpa PoC
  dibaca**— impact custom (unclaimed yield) di luar Impacts in Scope
  dan severity Medium tak berharga di tabel program. Urutan kerja yang
  benar: (1) petakan impact klaim ke baris Impacts in Scope secara
  verbatim dan severity ke baris berharga di tabel; (2) baru bangun PoC
  yang mendemonstrasikan impact verbatim itu. Impact yang tidak bisa
  dipetakan = jangan submit, sekuat apa pun mekanismenya.

### Kuantifikasi dampak dua sisi — plafon penyerang & angka bersih

Aturan kandidat (riset katalog; gerbang promosi
Radar berlaku) atas isi kolom "angka terukur" blok FACTS di
atas. Setiap kuantifikasi dampak WAJIB melaporkan **tiga
angka**, bukan satu: (1) **dana terekspos bruto**— saldo yang
bisa disentuh mekanisme pada state terukur; (2) **plafon sisi
penyerang**— min(dana terekspos, modal/likuiditas yang
realistis bisa dihimpun penyerang untuk serangan ini:
likuiditas flash loan yang benar-benar tersedia untuk aset
dan ukuran itu, modal sendiri yang masuk akal, atau batas
per-transaksi/per-blok yang mengikat); dan (3) **angka bersih
sesudah biaya serangan**— plafon itu dikurangi biaya
eksekusi serangan yang terukur (fee flash loan, gas, slippage
masuk/keluar, fee protokol di jalur serangan). Kelas
kehilangan dana (langsung/tidak langsung/tidak ada) dan
grading tetap dihitung dari angka-angka ini apa adanya —
plafon tidak pernah menaikkan klaim, ia hanya mencegah klaim
melampaui yang bisa benar-benar diambil. Basis bukti: Fei —
laporan berbayarnya membatasi dampak pada likuiditas flash
loan yang bisa dihimpun (batas 60.000 ETH), bukan pada total
dana protokol; Vesper — ±sepertiga dana berisiko habis untuk
fee serangan dan itu dilaporkan terbuka sebagai bagian dari
kuantifikasi. **Uji lapangan:**promosi menuntut ≥2 paket di
mana ketiga angka tercatat di blok FACTS dan setidaknya satu
keputusan (grading, kirim/tahan, atau eskalasi) berubah
karena angka plafon/bersihnya; dicatat di blok putusan paket.

### Sapuan fungsi-saudara sebelum paket dibangun

Aturan kandidat (riset katalog; gerbang promosi
Radar berlaku), melengkapi butir 5 gerbang di atas (root
cause sama = satu temuan berisi semua instans). Bila satu
invarian **terbukti gagal di satu fungsi**, sebelum paket
dibangun WAJIB dilakukan **sapuan fungsi-saudara**: enumerasi
tertulis semua fungsi lain yang berbagi invarian itu (jalur
saudara Metode Inti — supply/repay/force-repay/likuidasi,
deposit/release, mint/burn, dan keluarga sejenis di target
itu), masing-masing diperiksa terhadap kegagalan yang sama
dan didisposisi (gagal sama / kontrol berbeda / tidak
terjangkau) di record validasi. Instans yang gagal oleh
**kontrol yang sama**digabung ke temuan yang sama; laporan
terpisah hanya dibenarkan bila **kontrol yang gagalnya
berbeda atau kelas dampaknya berbeda**— dan alasan
pemisahannya ditulis di blok putusan. Basis bukti: Sovryn —
satu gerakan menghasilkan pasangan Critical + High dari dua
fungsi sekeluarga yang berbagi invarian kepemilikan;
menyapu saudara sesudah temuan pertama adalah cara pasangan
itu ditemukan, bukan keberuntungan kedua. **Uji lapangan:**
promosi menuntut ≥2 temuan tervalidasi yang sapuannya
tercatat — setidaknya satu menemukan instans saudara
tambahan (digabung atau terpisah dengan alasan tertulis) dan
setidaknya satu menutup keluarga itu sebagai bersih;
dicatat di record validasi temuan asal.

### Penutup Validasi — bekukan fakta & bukti (sebelum Laporan)

Setiap temuan yang lolos gerbang di atas ditutup dengan dua artefak;
tanpa keduanya, validasi belum selesai:

**Blok FACTS beku**— ditulis sekali di TEMUAN.md / record validasi
temuan, format tetap: judul; aset/target; pin/commit; root cause satu
kalimat; pemetaan impact verbatim ke daftar program; angka terukur;
id run PoC + hash output; tingkat validasi; kelas kehilangan dana;
snapshot scope yang memvalidasi; status cek duplikat + di mana dicek;
kedua id run investigator/reviewer; putusan reviewer. Setelah blok
ini ditulis, **faktanya beku**: Laporan hanya menyalinnya (aturan
salin di Laporan). Fakta yang tidak ada ditulis "tidak tercatat /
belum dibuktikan" — tidak pernah diisi inferensi. (Latar: pass gaya
anti-spam harus memasang ulang baris kehilangan-dana ke
paket-paket karena teks laporan telah bergeser dari catatan PoC —
drift fakta antara validasi dan laporan adalah mode kegagalan nyata
pipeline ini, dan blok beku menutupnya secara mekanis.)

**Manifest bukti SHA-256**— `evidence/MANIFEST.sha256` ditulis pada
saat validasi: daftar setiap file bukti temuan beserta hash
SHA-256-nya. Keputusan atas bukti versi lama tidak otomatis berlaku
untuk bukti penggantinya: edit apa pun pada sumber PoC/laporan
setelah validasi membuat manifest basi dan memaksa catatan
re-verifikasi sebelum paket boleh keluar (ceknya ada di Laporan).
Biayanya satu perintah `sha256sum` per paket; kelas error "paket
basi" menjadi terdeteksi mekanis, bukan karena ada yang ingat
memeriksa. (Pola dari AgntX-Hunter/BP5, pass 2 —
pola saja.)

## How findings are graded internally before a client/judge sees them


- **Impact × Likelihood, argued separately — never a gut-feel single score.**
  - **Zellic — report §2.2 (Zellic/publications)**: each finding gets Category, Severity, Likelihood, Impact as separate fields (e.g. "Category: Coding Mistakes · Severity: Critical · Likelihood: High · Impact: Critical"). Explicitly *no formula*: "a highly severe issue's impact may be attenuated by a low likelihood." Findings are ordered by *importance*, not strictly by impact — soft factors (client threat model, business needs) can promote an Informational above a Low.
  - **ChainSecurity — published reports**: severity derived from likelihood × impact per the **OWASP Risk Rating Methodology**; four ratings C/H/M/L. Their classic reports add a **system risk classification**: points per finding (C=30, H=10, M=4, L=1) summed into an overall system risk level.
  - **Cantina — Judging Processes + severity classifications (docs.cantina.security/standards/judging)**: severity from an Impact×Likelihood matrix (High impact + Low likelihood = Medium, not High). Both dimensions must be justified with evidence; a finding that argues only impact gets recalculated/downgraded by the judge. Severity caps: rounding errors / minor fee discrepancies are **at most Low even if infinitely repeatable**; findings requiring admin action are capped at Low.
  - **Sigma Prime — methodology page, "Severity classification"**: Critical = direct severe failure, immediate risk to funds/integrity; High = significant break of a *stated security property* under realistic conditions; Medium = meaningful weakness needing specific conditions or interaction with other issues; Low = hardening; Informational = quality/docs. "Related findings are linked so the report reflects combined risk, not just isolated issues" (chain your findings when grading).
- **The validity bar is a working PoC / reproduction.**
  - **Sigma Prime — methodology + audit pages**: reproductions for non-obvious findings are a deliverable of the manual-review phase; PoC exploits "where feasible and relevant, especially for complex or higher-risk issues."
  - **Cantina — docs.cantina.security/standards/judging + participation docs**: mandatory coded PoC for High/Medium in competitions (waived only for reputation ≥80, who may substitute a detailed step-by-step walkthrough). An incorrect PoC, one that doesn't demonstrate the claimed impact, or one resting on unrealistic assumptions → downgrade or invalidation.
  - **Cyfrin/CodeHawks — "Findings Validity" (docs.cyfrin.io/codehawks/findings-validity)**: vague claims are auto-rejected (e.g., asserting "potential reentrancy" without demonstrating the vulnerability). To rescue a vague claim, the auditor must supply a PoC proving significant system damage or DoS. Commonly rejected categories: gas optimizations, zero-address checks, admin input mistakes, UX/design preferences, EIP non-compliance with no external integration, view-function errors not causing fund loss, slippage without definite loss shown. **>85% invalid submissions = disqualification** from the contest — validity rate is itself graded.
  - **OpenZeppelin — audit blog post**: every report finding ships with context & rationale ("why it matters and how it could be exploited") plus step-by-step remediation — a finding that can't explain its exploit path doesn't ship.
- **Independent second review before delivery (the QA layer).**
  - **OpenZeppelin**: ≥2 auditors per codebase; lead-authored audit plan; internal tooling dashboard results catalogued and reviewed.
  - **Sigma Prime**: paired engineers (lead + independent finding reviewer); reporting phase adds senior-engineer review **and director-level oversight** before the PDF goes out.
  - **Trail of Bits**: weekly status updates force early internal confirmation — only *confirmed* vulnerabilities are described to the client each week.
  - **Sigma Prime — rolling-review page (sigmaprime.io/services/rolling-commit-review)**: candidate issues are discussed informally first, then *promoted* to confirmed findings once evidence is actionable; each is classified valid / invalid / design-accepted / duplicate / needs-more-evidence, with developer feedback gathered before final classification.

---

## Implications to encode in the pro skill (distilled)


1. **Precision checklist first** on any value-moving math: hand-rolled overflow/shift helpers, rounding direction *per path and composed across paths*, accumulator/index updates on *every* sibling path (repay vs force-repay vs liquidation), cached-state reset on empty/zero transitions, checkpoint segmentation on all branches.
2. **Divergence hunting as a named method** for L2/infra: enumerate every implementation of the same spec (EL, derive, prover host, verifier contract, off-chain services), diff their *parameters and edge semantics* (intervals, precompile tables, fee sources, EndOfSource), and verify deployed config on-chain before claiming impact.
3. **Ingest-path resource audit**: any unauthenticated input decoded/decompressed/allocated before a cheap authenticity check is a Critical candidate — and a known duplicate magnet; file fast or find the second-order variant.
4. **Trust-chain access control**: trace permissions transitively through forwarders, keepers, relayers and callbacks; the payable bug is rarely in the admin function itself.
5. **Report engineering**: end-to-end executable PoC on the production code path, severity argued against the platform's feasibility/downgrade rules, evidence captured before scope artifacts change, and an explicit duplicate check against the disclosed index before filing.
