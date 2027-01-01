# Web3 detail — Upgrade/governance & bridge (kelas 7–8)

> Paket: [W3-UPGRADE-01, W3-BRIDGE-01](metode-uji.md#routing-paket-ke-kelas)

Detail kelas 7–8 dari `../SKILL.md`: contoh nyata, pola korpus, cara kerja seharusnya, jalur uji lengkap, dan pola pertahanan. Buka saat target upgradeable/governance atau memverifikasi pesan lintas domain.

### 7. Upgrade, inisialisasi & governance
- **Permukaan:**governance/admin/upgrade.
- **Bentuk umum:**initializer tidak dilindungi; storage layout
  bentrok saat upgrade; aturan quorum/timelock tidak konsisten;
  migrasi merusak state.
- **Severity:**Sedang–Kritis. Naik: pengambilalihan di luar model
  admin yang didokumentasikan, atau rugi saat upgrade. Turun: kuasa
  admin memang didokumentasikan (itu bukan bug dengan sendirinya).
- **Bukti minimum:**versi/deployment, konfigurasi on-chain, model
  kepercayaan dari docs target, perubahan otoritas/state terbukti.
- **Alur uji:**1) Baca model admin dari docs: siapa memegang kunci
  apa, timelock berapa, jalur darurat apa. 2) Di fork dari deployment
  nyata: coba panggil initializer dari alamat asing; periksa proxy
  yang belum diinisialisasi. 3) Bandingkan storage layout antar-versi
  yang in-scope. 4) Uji jalur governance: quorum, jeda timelock,
  pembatalan proposal — cari jalan memintas yang tidak
  didokumentasikan. 5) Nilai hanya penyimpangan dari model tertulis.
- **Tool:**Foundry fork dari deployment live, `cast storage` untuk
  membaca slot inisialisasi/role.
- **Contoh nyata:**kelas ini jarang tampil sebagai laporan wiki
  tersendiri (menyatu di kelas Smart contracts); pola lapangannya
  adalah pola kami sendiri di beberapa audit — initializer proxy dan
  migrasi adalah permukaan pertama yang diperiksa pada target
  upgradeable (lihat modul domain skill utama). Di Immunefi: 88mph (2021, $42.000) — fungsi init yang tidak terlindungi pada kontrak yang bisa diinisialisasi siapa pun lebih dulu.
- **Pola terbukti (korpus):**Bypass terbukti di korpus BAC: front-running transaksi inisialisasi untuk menjadi admin/akuntan lebih dulu; dan pada kontrak berpola ownable, renounceOwnership yang tidak revert dapat membuat fungsi pemulihan bergate owner menjadi tak terjangkau.
- **Cara kerja seharusnya:**Implementasi upgradeable yang benar menginisialisasi implementation dan proxy tepat satu kali saat deployment, dengan initializer yang terkunci sehingga tidak ada jendela bagi pihak luar untuk menjadi owner pertama. delegatecall hanya boleh menuju implementation yang ditetapkan jalur governance, tidak pernah ke alamat yang berasal dari input pengguna tanpa whitelist, karena kode tujuan berjalan dalam konteks storage dan saldo pemanggil. Upgrade menjaga kompatibilitas storage layout — slot variabel lama tidak bergeser maknanya antar-versi — dan perubahan otoritas berjalan melalui timelock serta quorum yang didokumentasikan.
- **Pola berhasil — yang dicari:**Menurut SWC Registry (SWC-105), fungsi inisialisasi yang terekspos adalah jalur klasik pengambilalihan: constructor yang salah nama membuat kode inisialisasinya masuk ke runtime bytecode dan dapat dipanggil siapa pun untuk menginisialisasi ulang kontrak dan menjadi pemiliknya. SWC-112 memperingatkan delegatecall ke callee tak tepercaya: kode target dapat menulis storage apa pun milik pemanggil dan mengendalikan saldonya, jadi setiap forward/delegatecall dengan alamat atau calldata dari pengguna adalah titik uji utama. Periksa juga implementation proxy yang belum diinisialisasi pada deployment nyata: panggil initializer-nya dari alamat asing di fork dan lihat apakah peran admin berpindah.
- **Jalur — Inisialisasi deployment (proxy & implementation):**Seharusnya: Initializer implementation dan proxy berjalan tepat satu kali saat deployment dari alamat deployer, lalu terkunci; tidak ada jendela di mana pihak luar dapat menjadi owner/admin pertama. Pola yang sering terjadi: Fungsi init yang tidak terlindungi pada kontrak yang dapat diinisialisasi siapa pun lebih dulu (kasus 88mph yang dikutip katalog) dan nama constructor yang salah sehingga kode inisialisasi masuk runtime bytecode dan dapat dipanggil ulang (SWC-118 di SWC Registry). Variasi uji: Di fork dari deployment nyata: panggil initializer proxy dan implementation-nya dari alamat asing dan periksa apakah peran owner/admin berpindah atau state awal tertimpa; panggil initializer dua kali berturut-turut; bandingkan dengan kontrol alamat deployer; periksa slot storage penanda inisialisasi sebelum dan sesudah percobaan.
- **Jalur — Eksekusi upgrade & kompatibilitas storage layout:**Seharusnya: Upgrade hanya berjalan lewat jalur governance yang terdokumentasi (timelock + quorum), dan layout storage versi baru mempertahankan makna setiap slot lama; variabel baru ditambahkan tanpa menggeser slot yang sudah dipakai. Pola yang sering terjadi: Layout bentrok antar-versi membuat slot lama terbaca sebagai variabel lain sesudah upgrade; modifier initializer versi lama yang kedaluwarsa memungkinkan initializer dimasuki kembali di tengah inisialisasi (terlihat di 2 laporan pada checklist wiki). Variasi uji: Di fork: simulasikan upgrade ke implementation versi berikutnya, baca slot-slot kritis (owner, saldo agregat, penanda versi) sebelum dan sesudah dengan cast storage, dan jalankan satu aksi normal untuk melihat apakah makna state berubah; selama jendela inisialisasi versi baru, coba masuk kembali ke initializer dari kontrak lain; kontrolnya adalah state yang sama tanpa upgrade.
- **Jalur — delegatecall & forward ke target dinamis:**Seharusnya: delegatecall hanya menuju implementation yang ditetapkan governance atau alamat dari whitelist; alamat dan calldata dari input pengguna tidak pernah menjadi target delegatecall. Pola yang sering terjadi: delegatecall ke callee tak tepercaya memberi kode tujuan kuasa menulis storage apa pun milik pemanggil dan mengendalikan saldonya (SWC-112 di SWC Registry); fungsi forward generik pada proxy yang memanggil alamat tanpa kode dapat mengembalikan sukses dan merusak asumsi pemanggil (terlihat di 3 laporan pada checklist wiki). Variasi uji: Di fork: arahkan jalur forward/delegatecall ke kontrak jahat yang menulis slot owner/saldo pemanggil, dan ke alamat tanpa kode; amati apakah eksekusi sukses dan storage pemanggil berubah; kontrolnya adalah target implementation resmi; variasikan calldata untuk mencapai fungsi administratif pada konteks storage pemanggil.
- **Jalur — Voting, quorum & konstanta governance:**Seharusnya: Aturan quorum, ambang proposal, dan jeda timelock yang ditegakkan kode sama dengan yang didokumentasikan, dan tidak ada jalur pintas yang melewati jeda atau ambang itu. Pola yang sering terjadi: Konstanta governance yang dikodekan keras menyimpang dari dokumentasi sehingga nilai di antara keduanya dapat dipakai untuk melewati batas yang dijanjikan (terlihat di 3 laporan pada checklist wiki); front-running transaksi inisialisasi untuk menjadi admin lebih dulu adalah bypass yang dicatat katalog dari korpus BAC. Variasi uji: Di fork: bandingkan konstanta on-chain (ambang proposal, quorum, durasi timelock) dengan dokumentasi target, lalu coba ajukan proposal tepat pada nilai di antara keduanya; jalankan proposal lewat setiap jalur alternatif (darurat, guardian, eksekusi langsung) dan ukur apakah jeda timelock benar-benar berlaku di semua jalur; kontrolnya adalah proposal yang mengikuti jalur resmi penuh.
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah menutup seluruh jendela inisialisasi dan mengunci siapa yang boleh mengubah implementasi: dokumentasi proxy OpenZeppelin menetapkan fungsi initializer hanya dapat dipanggil paling banyak satu kali, kontrak implementasi wajib memanggil `Initializable._disableInitializers` di constructor-nya agar terkunci sejak deploy dan tidak dapat diambil alih, dan pemanggilan initializer sebaiknya diserahkan sebagai argumen `_data` ke constructor ERC1967Proxy agar proxy tidak pernah berada dalam keadaan belum terinisialisasi; untuk UUPS, `_authorizeUpgrade` wajib diberi kontrol akses dan mekanisme anti-bricking memeriksa upgrade tidak mematikan kemampuan upgrade itu sendiri. Ini sejalan dengan Trail of Bits building-secure-contracts: implementasi diinisialisasi segera (factory pattern mengurangi front-running inisialisasi), flag constructor menonaktifkan penggunaan langsung implementasi, proxy dan implementasi berbagi layout storage lewat base contract yang sama, dan konsistensinya diperiksa dengan slither-check-upgradability; SWC Registry menambahkan dua pagar — SWC-112 melarang delegatecall ke callee yang tidak tepercaya dan mewajibkan whitelist atas alamat target yang berasal dari pengguna, dan SWC-118 menutup kelas bug nama constructor yang salah lewat kata kunci `constructor` di compiler modern. Lapisan pendukungnya adalah jeda tata kelola: TimelockController OpenZeppelin memberi pengguna waktu keluar sebelum perubahan admin atau upgrade berlaku, dan event Initialized serta RoleGranted/RoleRevoked memberi bahan pemantauan off-chain. Dalam laporan, auditor membuktikan status inisialisasi implementasi dan proxy secara on-chain, siapa yang lolos `_authorizeUpgrade`, apakah `_disableInitializers` ada di constructor implementasi, dan apakah upgrade dikendalikan multisig plus timelock — setiap yang absen dilaporkan sebagai jalur pengambilalihan yang terbuka.

### 8. Bridge & verifikasi pesan
- **Permukaan:**lintas domain.
- **Bentuk umum:**asal pesan salah dipercaya; finalitas tidak
  memadai; pesan diproses ulang; pemetaan aset antar-chain tidak
  konsisten.
- **Severity:**Tinggi–Kritis untuk mint/release tidak sah;
  Rendah–Sedang bila efeknya gangguan yang pulih.
- **Bukti minimum:**domain asal/tujuan, aturan verifikasi/finalitas,
  state kedua sisi, aset dan batas dampak. (Modul Bridge di skill
  utama punya checklist khususnya sendiri.)
- **Alur uji:**1) Petakan alur pesan ujung-ke-ujung: pengirim →
  relayer/verifier → penerima; apa yang dibuktikan di tiap lompatan
  (asal, finalitas, jumlah, penerima). 2) Coba putar ulang pesan yang
  sama; ubah penerima/jumlah tanpa mengubah bukti; kirim dari domain
  yang salah. 3) Periksa pemetaan aset (token asal ↔ representasi)
  dan jalur keluar darurat. 4) Buktikan di fork/test lokal dua sisi
  bila venue mengizinkan; jika tidak, buktikan sisi penerima saja
  dengan pesan yang dibangun lokal.
- **Tool:**Foundry (fork dua chain bila memungkinkan), `cast` untuk
  state relayer/verifier.
- **Contoh nyata:**pola kami dari Modul Bridge (skill utama):
  verifikasi asal dan replay adalah dua hipotesis pertama; contoh
  disclosed per program dibaca dari halaman program di wiki saat
  belajar ahli target bridge tertentu. Di Immunefi: Wormhole (2022, $10.000.000 ke satya0x — rekor pembayaran bug bounty) — bug kritis pada kontrak bridge inti di Ethereum (implementasi proxy yang belum terinisialisasi); Polygon (2021, ±$2,2 jt) — penarikan tanpa pemeriksaan saldo; Polygon Plasma (2021, ±$2 jt) — double-spend pada mekanisme cabang.
- **Pola terbukti (korpus):**Kategori bridge & cross-chain menyumbang 78 teknik terindeks di korpus kontrak, dan dua dari pembayaran terbesar sepanjang sejarah bug bounty (Wormhole $10 jt, Aurora $6 jt) adalah bug bridge/messaging.
- **Cara kerja seharusnya:**Bridge yang benar hanya mengeksekusi pesan yang terbukti berasal dari kontrak pengirim yang sah di domain asal, dengan bukti (tanda tangan validator atau proof) yang terikat pada isi pesan persis — penerima, jumlah, token, dan nonce — dan setiap pesan diproses tepat satu kali. Finalitas ditegakkan sebelum dana dilepas: jumlah konfirmasi atau status final di chain asal diverifikasi, bukan diasumsikan dari keberadaan transaksi, dan pemetaan aset menjaga keseimbangan lock di asal ↔ mint di tujuan termasuk normalisasi desimal antar-chain. Jalur gagal punya jalan pulang yang terdefinisi: bila eksekusi di tujuan revert, token asal tidak tertahan terbakar tanpa jalur refund yang benar-benar dapat diklaim.
- **Pola berhasil — yang dicari:**Halaman uji lintas chain bugbounty.wiki (309 butir uji) menunjukkan bentuk yang berulang: memasangkan satu pesan lintas chain yang sah dengan data off-chain milik pesan lain dan memeriksa apakah adapter menerima ketidakcocokan itu (terlihat di 3 laporan), mengajukan bukti dengan root penarikan yang dipalsukan atau root output dari blok lebih awal untuk nomor blok yang lebih akhir, dan memutar ulang panggilan penarikan yang identik di chain hasil fork untuk melihat apakah buktinya masih sah. Kelompok uji lain dari halaman yang sama: tracker off-chain yang menerima transaksi masuk sebelum ambang konfirmasi atau memperlakukan transaksi pending sebagai settled, token yang desimalnya berbeda di dua chain diteruskan tanpa normalisasi, dan panggilan tujuan yang revert membuat token asal tetap terbakar tanpa refund. Periksa juga kredit fee atau rebate yang dibukukan tanpa leaf atau transfer pasangan di sisi lain — saldo naik tanpa pasangan adalah sinyal ketidakseimbangan lock↔mint.
- **Jalur — Pengiriman pesan & penguncian aset di chain asal:**Seharusnya: Aset dikunci/dibakar di asal dengan jumlah dan penerima tujuan yang tercatat persis, dan pesan yang diterbitkan mengikat isi itu (penerima, jumlah, token, nonce) sehingga tidak dapat diubah sesudahnya. Pola yang sering terjadi: Jumlah yang dikunci tidak kelipatan kuantum leaf sehingga sisanya tidak tercatat di leaf dan hilang diam-diam (terlihat di 3 laporan pada checklist lintas chain wiki, 309 butir), dan bridge dari chain ke dirinya sendiri mengunci lalu men-mint lagi sehingga suplai menggembung (1 laporan). Variasi uji: Di fork/test dua sisi: kirim jumlah yang bukan kelipatan kuantum/dasar pembulatan bridge dan bandingkan jumlah terkunci, yang tercatat di leaf/pesan, dan yang akhirnya dapat diklaim di tujuan; kirim pesan dengan chain tujuan sama dengan chain asal; kontrolnya adalah jumlah kelipatan rapi pada rute antar-chain normal.
- **Jalur — Verifikasi bukti & eksekusi pesan di chain tujuan:**Seharusnya: Verifikator memeriksa bukti terhadap root/state yang benar untuk blok yang diklaim, menolak root dari blok lain atau root komponen yang dipalsukan, dan adapter menolak pasangan pesan dengan data off-chain yang tidak cocok. Pola yang sering terjadi: Satu pesan sah dipasangkan dengan data off-chain milik pesan lain dan adapter menerimanya (terlihat di 3 laporan); root output dari blok lebih awal diajukan untuk nomor blok lebih akhir (4 laporan); root penarikan yang salah/nol lolos lewat validator pasca-upgrade (3 laporan) — semua dari checklist lintas chain wiki. Variasi uji: Di fork sisi penerima: ajukan pesan sah dengan data off-chain pesan lain, ajukan bukti dengan root dari blok lebih awal untuk klaim blok lebih akhir, dan ajukan payload anak dengan state root benar tetapi withdrawals root dipalsukan; sinyalnya adalah salah satu diterima; kontrolnya adalah pesan + bukti asli yang tidak diubah sama sekali.
- **Jalur — Penarikan akhir & replay bukti:**Seharusnya: Bukti penarikan dikonsumsi tepat satu kali dan terikat pada chain serta state asal; sesudah pesan diproses, pengajuan identik di chain yang sama atau chain hasil fork ditolak. Pola yang sering terjadi: Panggilan penarikan yang identik diputar ulang sesudah chain fork dan buktinya masih sah (terlihat di 1 laporan pada checklist lintas chain wiki); transaksi penarikan gagal dengan nonce yang sama menimpa hasil sukses di tracker (1 laporan). Variasi uji: Di fork: eksekusi satu penarikan sampai selesai (kontrol), ajukan panggilan yang byte-identik kedua kali di chain yang sama, lalu ajukan lagi di chain hasil fork dengan state sebelum penarikan; amati apakah dana terlepas lebih dari sekali atau penanda terkonsumsi tidak terbawa ke fork.
- **Jalur — Finalitas & tracker off-chain (konfirmasi, reorg):**Seharusnya: Layanan off-chain hanya memperlakukan transfer sebagai settled sesudah ambang konfirmasi/finalitas tercapai, dan reorg yang membatalkan transaksi membatalkan pula kredit atau status yang sudah diterbitkan. Pola yang sering terjadi: Tracker memasukkan transaksi yang masih pending di mempool dan pemeriksa suplai memperlakukannya sebagai settled (terlihat di 1 laporan); transaksi masuk diterima sebelum konfirmasi cukup lalu chain mengalami reorg (1 laporan); header pengganti untuk tinggi lebih awal tetap dapat dipilih sesudah ambang konfirmasi (1 laporan) — dari checklist lintas chain wiki. Variasi uji: Di test lokal dua sisi: daftarkan transaksi masuk ke tracker saat masih pending, lalu batalkan/reorg transaksi itu dan periksa apakah kredit di tujuan tetap ada; daftarkan sebelum ambang konfirmasi lalu paksa reorg melewati ambang dan coba pilih header pengganti untuk tinggi yang lebih awal; kontrolnya adalah transaksi yang menunggu konfirmasi penuh tanpa reorg.
- **Jalur — Kegagalan eksekusi di tujuan & refund:**Seharusnya: Bila panggilan di tujuan revert, aset asal tidak tertahan terbakar: ada jalur refund yang benar-benar dapat diklaim oleh pengirim asal, dan status refund hanya ditandai sesudah refund benar-benar terkirim. Pola yang sering terjadi: Panggilan lintas chain yang revert di tujuan membuat token asal tetap terbakar tanpa jalur refund (terlihat di 2 laporan); transaksi yang dibatalkan ditandai refunded padahal deposit refund-nya gagal, misalnya karena token sedang di-pause (1 laporan); refund mengalir ke alamat perantara/penandatangan, bukan ke pengirim asal (1 laporan) — dari checklist lintas chain wiki. Variasi uji: Di fork dua sisi: buat panggilan tujuan yang sengaja revert (penerima menolak, gas tidak cukup, token di-pause di sisi refund) dan telusuri status aset asal serta alamat yang menerima refund; coba klaim refund dari akun pengirim asal dan dari akun lain; kontrolnya adalah transfer sukses penuh pada rute yang sama.
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah verifikasi pesan berlapis oleh pihak yang independen sebelum pesan apa pun dieksekusi: model yang didokumentasikan Chainlink untuk CCIP memakai beberapa jaringan terdesentralisasi yang semuanya mengeksekusi dan memverifikasi setiap transaksi cross-chain, ditambah Risk Management Network — jaringan terpisah dengan implementasi berbeda bahasa dan tim berbeda — yang harus memberikan persetujuan kedua (secondary approval/blessing) secara eksplisit sebelum sebuah pesan menjadi executable, sehingga kompromi pada sistem utama saja tidak cukup untuk meloloskan pesan palsu; prinsip anti-replay dari SWC Registry (SWC-121) melengkapinya di sisi kontrak tujuan: hash/ID setiap pesan yang sudah diproses dicatat dan hanya pesan baru yang dieksekusi. Lapisan pendukungnya adalah pembatasan dampak dan penghentian darurat: dokumentasi rate limits CCIP Chainlink menjelaskan token bucket per token pool, per lane, dan per arah (capacity yang terisi ulang pada rate tertentu) yang membatasi nilai yang dapat bergerak dalam satu jendela waktu — dan dapat dikencangkan hingga praktis menghentikan satu lane saat insiden — sementara deteksi anomali Risk Management Network dapat menghentikan aktivitas cross-chain ketika pola aliran tidak wajar teramati. Dalam laporan, auditor membuktikan di target: apakah verifikasi pesan bergantung pada satu penandatangan/relayer atau pada quorum yang independen, apakah ada persetujuan lapis kedua yang terpisah dari jalur pengiriman, apakah ID pesan dicatat agar tidak dapat dieksekusi ulang, dan apakah rate limit serta saklar pause per lane dikonfigurasi — bridge yang memverifikasi dengan satu kunci tanpa rate limit dilaporkan sebagai desain yang membiarkan satu kompromi menguras seluruh dana.

### 7. Upgrade, inisialisasi & governance
Initializer tak dilindungi; storage layout bentrok; quorum/timelock
tak konsisten; migrasi merusak state. **Severity**Sedang–Kritis;
naik bila pengambilalihan di luar model admin terdokumentasi atau
rugi saat upgrade; kuasa admin terdokumentasi bukan bug sendiri.
**Bukti:**versi/deployment, konfigurasi on-chain, model kepercayaan
docs target, perubahan otoritas/state terbukti. **Alur:**baca model
admin (kunci, timelock, jalur darurat); fork deployment nyata coba
initializer dari alamat asing, periksa proxy/implementation belum
diinisialisasi; bandingkan layout antar-versi in-scope; uji quorum,
jeda, pembatalan — cari pintasan tak terdokumentasi; nilai hanya
penyimpangan dari model tertulis. Tool: Foundry fork live,
`cast storage` slot inisialisasi/role.
Sinyal: 88mph 2021 ($42 rb) init tak terlindungi; front-run
inisialisasi jadi admin; `renounceOwnership` tak revert membuat
pemulihan bergate owner tak terjangkau; SWC-105/118 constructor
salah nama masuk runtime; SWC-112 delegatecall callee tak tepercaya.
Jalur detail: inisialisasi proxy & implementation; upgrade &
layout (initializer lama reentry); delegatecall/forward dinamis
(forward ke alamat tanpa kode sukses palsu); voting/quorum/konstanta
vs dokumentasi dan jalur darurat/guardian/langsung melewati timelock.
Pertahanan: `_disableInitializers`, `_data` ke ERC1967Proxy, UUPS
`_authorizeUpgrade` bergate + anti-bricking, slither-check-
upgradability, multisig + timelock.

### 8. Bridge & verifikasi pesan
Asal pesan salah dipercaya; finalitas tak memadai; pesan diproses
ulang; pemetaan aset antar-chain tak konsisten. **Severity**
Tinggi–Kritis untuk mint/release tak sah; Rendah–Sedang gangguan
pulih. **Bukti:**domain asal/tujuan, aturan verifikasi/finalitas,
state kedua sisi, aset dan batas dampak; modul Bridge skill utama
punya checklist sendiri. **Alur:**petakan pesan ujung-ke-ujung
(pengirim → relayer/verifier → penerima; yang dibuktikan tiap
lompatan: asal, finalitas, jumlah, penerima); putar ulang pesan,
ubah penerima/jumlah tanpa mengubah bukti, kirim dari domain salah;
periksa pemetaan token asal ↔ representasi dan jalur keluar darurat;
buktikan fork/test dua sisi bila venue izinkan, jika tidak sisi
penerima dengan pesan lokal. Tool: Foundry fork dua chain, `cast`.
Sinyal: Wormhole 2022 ($10 jt ke satya0x, rekor) implementation
proxy belum terinisialisasi; Polygon 2021 (±$2,2 jt) penarikan tanpa
cek saldo, Plasma (±$2 jt) double-spend cabang; korpus bridge/
cross-chain 78 teknik; checklist lintas chain wiki 309 butir.
Jalur detail: penguncian asal (kuantum leaf sisa hilang, bridge ke
chain sendiri inflasi); verifikasi bukti (data off-chain pesan lain
dipasangkan, root blok awal untuk blok akhir, root palsu/nol);
penarikan & replay termasuk chain fork; finalitas/tracker off-chain
(pending dianggap settled, reorg, header pengganti); kegagalan
tujuan & refund (terbakar tanpa refund, ditandai refunded padahal
gagal/pause, refund ke perantara); kredit fee tanpa leaf pasangan.
Pertahanan: verifikasi independen berlapis (model CCIP DON + Risk
Management Network blessing), ID pesan anti-replay SWC-121, rate
limit token bucket per pool/lane/arah, pause per lane; satu kunci
tanpa rate limit = satu kompromi menguras dana.
