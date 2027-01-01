# Web3 detail — Token & liveness (kelas 9–10)

> Paket: [W3-TOKEN-01, W3-LIVE-01](metode-uji.md#routing-paket-ke-kelas)

Detail kelas 9–10 dari `../SKILL.md`. Buka saat integrasi token tidak standar atau operasi inti bisa macet. Paket uji berada di `metode-uji.md`; alur hunt ada di `../../hunt-methodology/SKILL.md`.

### 9. Asumsi token & adaptor
- **Permukaan:**integrasi.
- **Bentuk umum:**fee-on-transfer tidak dihitung; token rebasing;
  nilai balik (return value) token tidak ditangani; hook/ekstensi
  token (ERC-777/Token-2022) tak diperhitungkan.
- **Severity:**Rendah–Kritis. Naik: token benar-benar didukung
  protokol dan ruginya sistemik. Turun: token hipotetis di luar
  scope/dukungan.
- **Bukti minimum:**bukti token didukung, semantik token, jumlah
  dicatat vs diterima, delta pada pengguna/protokol.
- **Alur uji:**1) Daftar token yang benar-benar didukung (dari
  deployment/docs, bukan tebakan). 2) Untuk tiap jalur deposit/
  transfer, bandingkan jumlah yang dicatat internal vs perubahan
  saldo nyata memakai token uji berperilaku khusus: fee-on-transfer,
  return-false, rebasing, callback hook. 3) Periksa apakah protokol
  mengukur saldo sebelum/sesudah atau percaya parameter jumlah.
- **Tool:**Foundry dengan token mock berperilaku khusus (pola uji
  standar kami), Slither (detektor penanganan transfer).
- **Contoh nyata (wiki):**tips kelas Smart contracts di wiki
  menyebut persis uji ini — "a token that returns false instead of
  reverting, a fee-on-transfer token, and a native transfer to a
  contract that rejects ether; compare the credited internal balance
  with the actual balance change every time."
- **Cara kerja seharusnya:**Integrasi token yang benar tidak mengasumsikan perilaku ERC-20 standar dari token mana pun yang didukung: jumlah yang dikreditkan diukur dari perubahan saldo nyata (balanceOf sesudah dikurangi sebelum transfer), bukan dari parameter jumlah yang diminta, dan semua transfer memakai wrapper aman yang menangani token tanpa nilai balik maupun token yang mengembalikan false tanpa revert. Desimal dibaca dari token itu sendiri dan diskalakan secara eksplisit, hook transfer (ERC-777 dan sejenisnya) diperlakukan sebagai panggilan eksternal penuh, dan desain tetap konsisten bila token dapat di-upgrade, di-pause, atau memiliki blocklist. Token fee-on-transfer dan rebasing hanya didukung bila akuntansi protokol memang dirancang untuk saldo yang berubah di luar transfer.
- **Pola berhasil — yang dicari:**Checklist integrasi token Trail of Bits (dari building-secure-contracts, diterbitkan ulang di ethereum.org) mendaftar perilaku token nyata yang berulang kali merusak integrasi: USDT tidak mengembalikan nilai dari transfer, token ber-fee seperti STA dan PAXG memotong jumlah di perjalanan, Ampleforth mengubah saldo di luar transfer, dan desimal token nyata berkisar dari 2 sampai 24 — uji pertama adalah membandingkan jumlah tercatat internal dengan perubahan saldo aktual untuk tiap token yang didukung. Halaman kelas wiki merumuskan uji yang sama dari sisi laporan: coba token yang mengembalikan false alih-alih revert, token fee-on-transfer, dan transfer native ke kontrak yang menolak Ether, lalu periksa apakah protokol mengkreditkan lebih dari yang diterima atau melanjutkan eksekusi setelah transfer gagal. Periksa juga penerima yang masuk blocklist token atau token yang sedang di-pause: apakah satu transfer yang mustahil sukses itu dapat menggagalkan jalur kritis protokol secara permanen.
- **Jalur — Deposit & pengkreditan dari token yang didukung:**Seharusnya: Jumlah yang dikreditkan diukur dari perubahan saldo nyata kontrak (balanceOf sesudah dikurangi sebelum), bukan dari parameter jumlah yang diminta pengirim. Pola yang sering terjadi: Token fee-on-transfer memotong jumlah di perjalanan sehingga protokol mengkreditkan lebih dari yang diterima (token ber-fee seperti STA dan PAXG dalam checklist integrasi token Trail of Bits yang dikutip katalog); konteks fee-on-transfer dan rebasing adalah konteks tersendiri di halaman pelajaran wiki. Variasi uji: Di fork: deposit jumlah yang sama memakai tiga token mock — ERC-20 polos (kontrol), fee-on-transfer dengan potongan diketahui, dan token yang mengembalikan false tanpa revert — lalu bandingkan jumlah tercatat internal terhadap perubahan saldo nyata kontrak untuk tiap token.
- **Jalur — Transfer keluar & penanganan nilai balik:**Seharusnya: Semua transfer keluar memakai wrapper aman yang memeriksa keberhasilan secara eksplisit, menangani token tanpa nilai balik (pola USDT) maupun yang mengembalikan false, dan menghentikan eksekusi bila transfer gagal. Pola yang sering terjadi: Nilai balik transfer yang tidak diperiksa (SWC-104 di SWC Registry) dan token yang mengembalikan false alih-alih revert membuat protokol melanjutkan eksekusi sesudah transfer yang gagal; perintah transfer native ke kontrak yang menolak Ether tetap dilanjutkan ke perintah berikutnya oleh dispatcher (pola yang dicatat halaman pelajaran wiki sebagai tetap bekerja di 2025). Variasi uji: Di fork: arahkan penarikan/pembayaran ke penerima kontrak yang menolak Ether dan ke token mock yang mengembalikan false, lalu amati apakah state internal tetap berubah seolah pembayaran berhasil; bandingkan dengan kontrol penerima EOA dan token yang revert saat gagal.
- **Jalur — Token yang saldonya berubah sendiri (rebasing & deflasi):**Seharusnya: Akuntansi protokol tetap konsisten bila saldo token berubah di luar transfer — rebase positif/negatif dan deflasi diperhitungkan sebagai perubahan suplai, bukan sebagai deposit atau keuntungan pengguna tertentu. Pola yang sering terjadi: Ampleforth mengubah saldo di luar transfer (checklist Trail of Bits yang dikutip katalog) sehingga counter internal yang diasumsikan tetap menyimpang dari saldo nyata; token deflasi yang di-bridge dibayar router berbeda dari yang dikreditkan saat rekonsiliasi (terlihat di 1 laporan pada checklist lintas chain wiki). Variasi uji: Di fork: pegang posisi dengan token rebasing mock, picu rebase positif dan negatif tanpa transfer apa pun, lalu jalankan redeem dan bandingkan hasil terhadap nilai yang seharusnya dari proporsi suplai; kontrolnya adalah token non-rebasing dengan urutan aksi yang sama; ukur penyimpangan counter internal dari saldo nyata sesudah tiap rebase.
- **Jalur — Normalisasi desimal & skala antar-konteks:**Seharusnya: Desimal dibaca dari token itu sendiri dan setiap konversi antar-token atau antar-chain diskalakan secara eksplisit; tidak ada asumsi 18 desimal yang dikodekan keras. Pola yang sering terjadi: Desimal token nyata berkisar dari 2 sampai 24 (checklist Trail of Bits yang dikutip katalog) sehingga asumsi tetap menggelembungkan atau memangkas nilai; saldo dan saham yang dilaporkan provider tidak cocok skala desimalnya (terlihat di 2 laporan pada checklist wiki); token dengan desimal berbeda di dua chain diteruskan tanpa normalisasi (1 laporan pada checklist lintas chain wiki). Variasi uji: Di fork: jalankan deposit dan redeem yang sama dengan token mock berdesimal 2, 6, dan 24 dan bandingkan nilai ternormalisasi yang dikreditkan terhadap kontrol token 18 desimal; pada rute bridge, kirim token yang desimalnya berbeda di dua sisi dan periksa apakah jumlah di tujuan diskalakan atau diteruskan mentah.
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah tidak pernah berasumsi token berperilaku seperti ERC-20 ideal: checklist integrasi token Trail of Bits (building-secure-contracts) mewajibkan pemeriksaan menyeluruh sebelum integrasi — menjalankan slither-check-erc untuk kesesuaian standar, memastikan token tidak upgradeable, pausable, atau blacklistable oleh owner-nya (karena owner token dapat menjebak integrator), dan memperhitungkan bahwa token fee-on-transfer atau deflationary akan merusak pembukuan yang mengasumsikan jumlah diterima sama dengan jumlah dikirim; checklist yang sama memperingatkan flash minting menuntut pemeriksaan overflow yang ketat dan hook ERC-777 adalah panggilan eksternal yang membuka reentrancy. Lapisan pendukungnya adalah verifikasi hasil di setiap interaksi: SWC Registry (SWC-104) mewajibkan nilai balik panggilan token diperiksa karena sebagian token mengembalikan false alih-alih revert, dan pembukuan berbasis selisih saldo aktual sebelum–sesudah transfer membuat token berbiaya tidak dapat menggerus akuntansi secara diam-diam. Dalam laporan, auditor mendaftar setiap token yang didukung target, membuktikan sifatnya terhadap checklist Trail of Bits (upgradeable/pausable/blacklist/fee-on-transfer/hook), memeriksa apakah target mengukur jumlah yang benar-benar diterima atau percaya pada parameter nominal, dan merekomendasikan safe-transfer wrapper serta allowlist token yang lolos checklist bila target menerima token arbitrer tanpa pemeriksaan.

### 10. Liveness & dana terkunci (freeze)
- **Permukaan:**kontrak, keeper, worker.
- **Bentuk umum:**antrean tak dapat maju; ketergantungan tunggal
  gagal; beban pemrosesan tak terbatas (loop atas data yang tumbuh);
  jalur keluar (withdraw/unstake) tidak tersedia.
- **Severity:**Rendah–Kritis. Naik: freeze permanen/material tanpa
  pemulihan. Turun: gangguan singkat dengan jalur alternatif.
- **Bukti minimum:**operasi yang berhenti, pihak terdampak,
  durasi/batas, jalur pemulihan yang tersedia atau terbukti absen —
  plus dana terdampak terukur (saldo nyata, bukan TVL mentah).
- **Alur uji:**1) Daftar operasi yang harus selalu bisa maju
  (withdraw, unstake, klaim, likuidasi) dan dependensinya (keeper,
  oracle, antrean, batas loop). 2) Cari input/state yang membuat satu
  operasi revert permanen: item antrean beracun, array yang tumbuh
  tanpa batas, penerima yang menolak transfer. 3) Buktikan di fork
  bahwa operasi korban gagal sesudah state pemicu terbentuk, dan
  tidak ada jalur alternatif. 4) Ukur dana yang terkunci dari saldo
  nyata dan cek aktivitas terakhirnya.
- **Tool:**Foundry fork; `cast` untuk saldo dan state antrean
  on-chain.
- **Contoh nyata (wiki):**pola DoS di halaman kelas Smart contracts
  — "a permissionless retry or a dust request blocks the owner or
  another user from acting", termasuk penarikan yang menjadi
  permanen tidak bisa diklaim karena state periode berubah.
- **Pola terbukti (korpus):**Kategori DoS & griefing kontrak menyumbang 77 teknik terindeks di korpus kontrak; bentuk terbayarnya hampir selalu yang mengunci dana atau menghentikan penarikan, bukan yang sekadar menghabiskan gas penyerang sendiri.

- **Cara kerja seharusnya:**Implementasi yang liveness-nya benar menjamin operasi inti — withdraw, unstake, klaim, likuidasi — selalu dapat maju: tidak ada loop yang jumlah iterasinya tumbuh dari data yang dapat ditambah pengguna tanpa batas (atau loop dipaginasi dan dibatasi), dan pembayaran memakai pola pull, di mana penerima menarik dananya sendiri, alih-alih push ke banyak penerima dalam satu transaksi, sehingga satu penerima yang revert tidak menghentikan semua orang. Kontrak tidak mengasumsikan saldonya hanya berubah lewat fungsi deposit, karena Ether dapat dipaksa masuk lewat selfdestruct atau alamat yang dihitung sebelum deployment. Setiap dependensi tunggal (keeper, oracle, antrean) punya jalur pemulihan atau batas waktu yang terdokumentasi.
- **Pola berhasil — yang dicari:**Dokumentasi keamanan Solidity memperingatkan loop yang jumlah iterasinya bergantung pada nilai storage dapat melewati batas gas blok dan membuat kontrak macet pada titik tertentu, dan bahwa penerima transfer dapat memblokir kemajuan kontrak pengirim — dua bentuk DoS yang dicari dengan menumbuhkan array atau antrean dari akun pengguna biasa lalu membuktikan operasi korban tidak lagi muat dalam satu blok atau selalu revert. Halaman kelas wiki mencatat bentuk yang terbayar dari sisi laporan: retry permissionless atau permintaan dust yang menghalangi owner atau pengguna lain untuk bertindak, dan penarikan yang menjadi tidak dapat diklaim secara permanen karena state periode berubah. Uji konkretnya: buat item antrean beracun atau penerima yang menolak transfer, lalu buktikan di fork bahwa operasi yang wajib selalu bisa maju itu gagal dan tidak ada jalur alternatif.
- **Jalur — Penarikan massal bergaya push (distribusi ke banyak penerima):**Seharusnya: Pembayaran memakai pola pull — tiap penerima menarik dananya sendiri — atau distribusi push mengisolasi kegagalan per penerima sehingga satu penerima yang revert tidak menghentikan penerima lain. Pola yang sering terjadi: Satu penerima yang menolak transfer memblokir seluruh pengiriman (DoS dengan panggilan gagal, SWC-113 di SWC Registry); pola dari halaman kelas wiki yang dikutip katalog: retry permissionless atau permintaan dust menghalangi owner atau pengguna lain untuk bertindak. Variasi uji: Di fork: daftarkan satu penerima kontrak yang selalu revert di antara penerima normal, picu distribusi, dan amati apakah semua pembayaran berhenti; bandingkan dengan kontrol tanpa penerima jahat dan dengan varian di mana penerima jahat berada di awal vs akhir daftar; periksa apakah ada jalur klaim individual yang tetap bisa dipakai korban.
- **Jalur — Loop atas data yang tumbuh dari pengguna:**Seharusnya: Tidak ada loop yang jumlah iterasinya ditentukan data yang dapat ditambah pengguna tanpa batas; pemrosesan antrean/array dipaginasi atau dibatasi sehingga operasi inti selalu muat dalam batas gas satu blok. Pola yang sering terjadi: Loop atas array/antrean yang terus tumbuh melewati batas gas blok dan mengunci kontrak pada titik tertentu (SWC-128 di SWC Registry); kategori DoS & griefing menyumbang 77 teknik terindeks di korpus kontrak wiki yang dikutip katalog. Variasi uji: Di fork: tambahkan entri antrean/array dari banyak akun pengguna biasa sampai operasi inti (withdraw, settle, distribusi) mendekati batas gas blok, ukur gas per operasi pada beberapa ukuran data, dan tunjukkan titik di mana operasi tidak lagi muat; kontrolnya adalah operasi yang sama pada data awal yang kecil.
- **Jalur — Antrean penarikan/klaim & flag per periode:**Seharusnya: Antrean penarikan diproses berurutan dengan flag klaim per periode yang hanya menandai periode yang sudah matang, dan jalur rescue untuk akun bermasalah tidak mengorbankan klaim pengguna lain. Pola yang sering terjadi: Rescue untuk akun ter-blocklist dengan penarikan pending dan flag klaim penarikan per periode adalah tempat temuan tersendiri (terlihat di 21 laporan pada daftar "where it is found" halaman pelajaran wiki); penarikan menjadi tidak dapat diklaim permanen karena state periode berubah (pola DoS halaman kelas wiki yang dikutip katalog). Variasi uji: Di fork: antrekan penarikan, ubah state periode sebelum klaim, lalu coba klaim dan periksa apakah haknya hilang permanen; picu jalur rescue untuk satu akun bermasalah dan periksa apakah flag klaim pengguna lain ikut tertandai; kontrolnya adalah klaim yang dilakukan sebelum perubahan state periode.
- **Jalur — Ketergantungan tunggal & saldo yang dipaksakan:**Seharusnya: Operasi inti tidak bergantung pada satu keeper/oracle/antrean tanpa jalur pemulihan atau batas waktu, dan logika tidak mengasumsikan saldo kontrak hanya berubah lewat fungsi resmi. Pola yang sering terjadi: Ether yang dipaksa masuk lewat selfdestruct atau alamat pra-hitung merusak asumsi kesetaraan saldo (saldo Ether tak terduga, SWC-132 di SWC Registry); selfdestruct yang tidak terlindungi juga merupakan entri akses tersendiri (SWC-106). Variasi uji: Di fork: paksa Ether masuk ke kontrak target lewat selfdestruct kontrak pendana dan lewat pengiriman ke alamat CREATE2 sebelum deployment, lalu jalankan operasi yang membaca saldo (distribusi proporsional, pemeriksaan ambang, penarikan sisa) dan amati penyimpangannya; hentikan keeper/oracle di test lokal dan ukur berapa lama operasi inti tetap bisa maju lewat jalur alternatif; kontrolnya adalah urutan yang sama tanpa injeksi saldo.
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah merancang agar satu kegagalan eksternal tidak pernah membekukan dana semua orang: SWC Registry (SWC-113) menetapkan pola pull over push — setiap pembayaran diisolasi menjadi transaksi yang diprakarsai penerimanya sendiri, bukan digabung dalam satu transaksi atau loop, dengan asumsi setiap external call dapat gagal dan kegagalannya ditangani; SWC-128 melarang loop atas array yang ukurannya tidak dikenal atau terus tumbuh, dan bila tak terhindarkan pemrosesan direncanakan tersebar lintas beberapa blok/transaksi agar tidak menabrak block gas limit. Dua pagar lain menutup sumber freeze yang kurang obvious: SWC-106 mengarahkan agar selfdestruct dihapus kecuali benar-benar diperlukan, dan bila diperlukan dilindungi skema multisig; SWC-132 melarang pemeriksaan kesetaraan ketat atas saldo Ether, karena Ether dapat dipaksa masuk lewat selfdestruct tanpa memicu fallback sehingga asumsi saldo eksak dapat berubah menjadi DoS permanen. Lapisan pendukungnya adalah jalur keluar darurat yang tetap hidup ketika jalur utama macet — penarikan individual yang tidak bergantung pada keberhasilan pihak lain — plus event dan pemantauan (per Trail of Bits) untuk mendeteksi antrean proses yang berhenti bergerak. Dalam laporan, auditor membuktikan di target: apakah distribusi memakai push dalam loop, apakah ada loop atas himpunan yang dapat ditumbuhkan pengguna, apakah selfdestruct dapat dipanggil tanpa persetujuan banyak pihak, dan apakah logika bergantung pada kesetaraan saldo — lalu merekomendasikan konversi ke pola pull dan pemecahan pemrosesan massal sebagai perbaikan liveness.

Paket uji tambahan ada di `metode-uji.md`; aturan Gate 8/8X/9/10 berlaku sesuai `../../../RULES.md`.

### 9. Asumsi token & adaptor
Fee-on-transfer tak dihitung; rebasing; return value tak ditangani;
hook/ekstensi ERC-777/Token-2022 tak diperhitungkan. **Severity**
Rendah–Kritis; naik hanya token benar-benar didukung dan rugi
sistemik, turun token hipotetis di luar scope/dukungan. **Bukti:**
token didukung, semantiknya, dicatat vs diterima, delta pengguna/
protokol. **Alur:**daftar token didukung dari deployment/docs bukan
tebakan; tiap deposit/transfer bandingkan tercatat internal vs
perubahan saldo nyata dengan mock fee-on-transfer, return-false,
rebasing, callback hook; periksa protokol mengukur saldo
sebelum/sesudah atau percaya parameter jumlah. Tool: Foundry mock
khusus, Slither detektor transfer.
Sinyal wiki: return false, fee-on-transfer, native ke penolak Ether —
bandingkan kredit vs delta aktual tiap kali. Trail of Bits: USDT
tanpa return, STA/PAXG ber-fee, Ampleforth rebase, desimal 2–24,
upgradeable/pausable/blacklistable, flash mint overflow.
Jalur detail: deposit & pengkreditan (kredit = delta saldo);
transfer keluar & nilai balik (SWC-104, dispatcher lanjut sesudah
transfer native gagal); rebasing/deflasi; normalisasi desimal antar
token/chain; penerima blocklist/token pause menggagalkan jalur
kritis permanen. Pertahanan: slither-check-erc, safe-transfer
wrapper, allowlist lolos checklist, akuntansi selisih saldo.

### 10. Liveness & dana terkunci (freeze)
Antrean tak maju; dependensi tunggal gagal; loop atas data tumbuh;
withdraw/unstake tak tersedia. **Severity**Rendah–Kritis; naik
freeze permanen/material tanpa pemulihan, turun gangguan singkat
berjalur alternatif. **Bukti:**operasi berhenti, terdampak,
durasi/batas, pemulihan tersedia atau terbukti absen, dana terkunci
dari saldo nyata bukan TVL mentah. **Alur:**daftar operasi wajib
maju (withdraw, unstake, klaim, likuidasi) + dependensi (keeper,
oracle, antrean, batas loop); cari input/state membuat revert
permanen (item antrean beracun, array tumbuh, penerima penolak);
buktikan fork operasi korban gagal sesudah pemicu dan tak ada
alternatif; ukur dana terkunci + aktivitas terakhir. Tool: Foundry
fork, `cast` saldo/antrean.
Sinyal: DoS wiki — retry permissionless/dust menghalangi owner/
pengguna lain, penarikan permanen tak ter-klaim karena state periode
berubah; korpus DoS/griefing 77 teknik, yang terbayar mengunci dana/
menghentikan penarikan bukan sekadar gas penyerang.
Jalur detail: push distribution satu penerima revert memblokir semua
(SWC-113 pull over push); loop data pengguna melewati gas blok
(SWC-128 paginasi); antrean/flag per periode & rescue blocklist (21
laporan); dependensi tunggal & saldo dipaksakan selfdestruct/CREATE2
(SWC-132 jangan kesetaraan saldo ketat, SWC-106 selfdestruct
multisig/hapus); jalur keluar darurat tetap hidup.
