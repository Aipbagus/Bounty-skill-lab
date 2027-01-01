# Web3 detail — Oracle & siklus hidup state (kelas 3–4)

> Paket: [W3-ORACLE-01, W3-STATE-01](metode-uji.md#routing-paket-ke-kelas)

Detail kelas 3–4 dari `../SKILL.md`: contoh nyata, pola korpus, cara kerja seharusnya, jalur uji lengkap, dan pola pertahanan. Buka saat target membaca harga/likuidasi atau punya mesin state/klaim/settlement.

### 3. Oracle, pricing & likuidasi
- **Permukaan:**komposisi protokol.
- **Bentuk umum:**harga basi (staleness tidak dicek); desimal/unit
  salah; asumsi likuiditas tidak valid (spot price pool dangkal);
  pricing likuidasi menyimpang dari harga pasar.
- **Severity:**Sedang–Kritis. Naik: kerugian bersih yang layak
  secara ekonomi (modal wajar, pasar nyata). Turun: butuh asumsi
  modal/pasar tidak realistis.
- **Bukti minimum:**sumber harga + satuan + waktu, asumsi
  likuiditas, perhitungan hasil bersih dan pihak yang rugi, di fork
  dengan harga yang bisa dipertahankan.
- **Alur uji:**1) Petakan setiap pembacaan harga: sumber, satuan/
  desimal, cek staleness (round completeness, timestamp ≠ 0), dan
  konsumen hilirnya. 2) Di fork, bekukan harga basi / gerakkan harga
  spot pool dangkal dalam batas modal wajar; jalankan aksi yang
  dihargai darinya (borrow, likuidasi, redeem). 3) Untuk likuidasi:
  bandingkan fee yang dibayar ke likuidator vs yang benar-benar
  dipotong dari kolateral peminjam — selisihnya sering dibayar dari
  saldo bersama (pooled). 4) Hitung hasil bersih sesudah biaya dan
  modal; nyatakan pihak yang rugi.
- **Tool:**Foundry fork dengan manipulasi state oracle/pool;
  `cast` untuk membaca round data on-chain.
- **Contoh nyata (wiki):**pola liquidation fees (583 laporan) —
  melikuidasi akun yang kolateralnya lebih kecil dari fee terhitung:
  fee penuh ditransfer dari saldo bersama protokol sementara hanya
  sisa kolateral yang dipotong dari peminjam; pola oracle staleness
  (497 laporan) — kontrak tidak memvalidasi kelengkapan round dan
  timestamp sebelum memakai harga. Di Immunefi: Fei (2021, $800.000) — komposisi flash loan lintas fungsi yang menggerakkan harga dan posisi sekaligus.
- **Pola terbukti (korpus):**Kategori oracle & integrasi eksternal menyumbang 90 teknik terindeks di korpus kontrak pintar — permukaan integrasi (feed, bridge, adapter) adalah tempat kelas ini paling sering terbukti. Kategori manipulasi harga & flash loan menyumbang 101 teknik terindeks di korpus kontrak; komposisi lintas protokol (bukan satu fungsi) adalah bentuk yang terbayar besar.
- **Cara kerja seharusnya:**Konsumen oracle yang benar memperlakukan setiap pembacaan harga sebagai input tak tepercaya: dari latestRoundData ia memeriksa answer > 0, updatedAt tidak nol dan tidak lebih tua dari ambang yang diturunkan dari heartbeat feed, serta membaca decimals dari feed alih-alih mengasumsikan 8 atau 18. Feed bergaya Chainlink hanya menulis harga baru saat deviasi melewati ambang atau heartbeat berlalu, jadi harga lama adalah keadaan normal yang harus ditolak secara aktif oleh konsumen, bukan oleh feed. Harga untuk likuidasi dan borrow tidak boleh berasal dari spot price satu pool yang dapat digerakkan dalam satu transaksi; implementasi yang benar memakai feed agregat atau TWAP dan punya perilaku terdefinisi (pause/revert) saat oracle gagal. Fee likuidasi yang benar dipotong dari kolateral peminjam itu sendiri dan dibatasi nilai sitaannya, tidak pernah dibayar dari saldo bersama protokol.
- **Pola berhasil — yang dicari:**Halaman kelas wiki menempatkan staleness oracle dan fee likuidasi di antara konteks terbesar kelas ini: uji yang terbukti berulang adalah melikuidasi akun yang kolateralnya lebih kecil dari fee yang dihitung lalu memeriksa apakah fee yang diterima likuidator melebihi yang dipotong dari peminjam (terlihat di 11 laporan), serta pengulangan buat-likuidasi akun underfunded agar fee tak terbatas dibayar dari kolateral bersama (11 laporan). Dokumentasi Chainlink menegaskan feed tidak pernah memberi tahu bahwa harganya basi — konsumen sendiri yang wajib memeriksa updatedAt, dan latestAnswer tidak membawa timestamp sama sekali, sehingga pemakaiannya untuk keputusan bernilai adalah pola yang dicari. Periksa juga konsumen yang membaca cadangan spot pool dangkal atau cache harga yang dipakai ulang lintas epoch, sesuai konteks oracle cache reuse yang dicatat halaman kelas wiki.
- **Jalur — Pembacaan harga oleh konsumen (borrow, redeem, valuasi):**Seharusnya: Konsumen membaca latestRoundData dan menolak harga yang tidak segar: answer > 0, updatedAt tidak nol dan tidak lebih tua dari ambang heartbeat feed, decimals dibaca dari feed, dan ada perilaku terdefinisi (pause/revert) saat oracle gagal. Pola yang sering terjadi: Konsumen memakai harga basi atau round yang tidak lengkap tanpa validasi (pola oracle staleness; kategori oracle & integrasi eksternal menyumbang 90 teknik terindeks di korpus kontrak wiki), termasuk perlindungan stop-loss/take-profit yang terkunci revert sampai mark segar dibayar (terlihat di 7 laporan). Variasi uji: Di fork: bekukan feed pada round lama (timestamp mundur jauh melewati heartbeat) lalu jalankan aksi yang dihargai darinya — borrow, redeem, buat perlindungan — dan amati apakah aksi tetap lolos memakai harga basi; bandingkan dengan kontrol pada harga segar; variasikan answer ke nol/negatif dan updatedAt ke nol dan catat mana yang ditolak.
- **Jalur — Update feed & perilaku saat oracle membeku:**Seharusnya: Feed hanya menulis harga baru saat deviasi melewati ambang atau heartbeat berlalu, dan saat feed membeku protokol memilih berhenti secara aman: aksi yang bergantung harga berhenti, bukan berjalan dengan harga terakhir seolah segar. Pola yang sering terjadi: Selama oracle freeze, pengguna dapat melikuidasi dirinya sendiri untuk melewati spread penutupan yang dibekukan (variasi bypass terlihat di 8 laporan) dan jalur keluar sukarela dialihkan lewat likuidasi diri untuk menghindari biaya normal (konteks staleness terlihat di 5 laporan untuk pola likuidasi diri saat freeze). Variasi uji: Di fork: bekukan oracle, jadikan akun sendiri terlikuidasi dengan menarik kas bebas atau membiarkan carry tak terjamin, lalu likuidasi diri dan bandingkan total biaya terhadap kontrol penutupan sukarela pada harga segar; periksa juga apakah pembuatan/penggantian perlindungan revert untuk semua akun sampai mark diperbarui.
- **Jalur — Konsumsi harga saat likuidasi & pembayaran fee:**Seharusnya: Fee dan bonus likuidasi dihitung dari harga yang sama segarnya dengan harga penilaian posisi, dipotong dari kolateral peminjam itu sendiri, dan dibatasi nilai sitaan; likuidator tidak pernah menerima lebih dari yang dipotong. Pola yang sering terjadi: Fee yang dibayar ke likuidator melebihi yang dipotong dari peminjam sehingga selisihnya ditanggung saldo bersama protokol (terlihat di 11 laporan), fee terpotong tetapi tidak dibayarkan (7 laporan), dan ketidaksesuaian fee terbatas (capped) antara payout dan potongan aktual (6 laporan) — semua dari konteks liquidation fees halaman pelajaran wiki. Variasi uji: Di fork: buat akun yang kolateralnya lebih kecil dari fee terhitung, likuidasi, dan bandingkan tiga angka — fee yang diterima likuidator, yang dipotong dari peminjam, dan perubahan saldo bersama protokol; ulangi dengan akun underfunded yang dibuat dan dilikuidasi berulang kali (bypass yang terlihat di 11 laporan) dan ukur kebocoran per siklus terhadap kontrol satu likuidasi wajar.
- **Jalur — Pricing dari pool/spot & komposisi lintas fungsi:**Seharusnya: Harga untuk keputusan bernilai berasal dari feed agregat atau TWAP yang tidak dapat digerakkan satu transaksi, dan urutan aksi lintas fungsi dalam satu transaksi tidak dapat memakai harga yang digerakkan aksi itu sendiri. Pola yang sering terjadi: Harga spot pool dangkal digerakkan dalam satu transaksi (sering dibiayai flash loan) lalu dipakai fungsi lain untuk borrow/redeem/likuidasi pada harga hasil gerakan itu (kategori manipulasi harga & flash loan menyumbang 101 teknik terindeks di korpus kontrak wiki). Variasi uji: Di fork: gerakkan harga spot pool dengan swap besar (dengan dan tanpa flash loan) lalu dalam transaksi/blok yang sama jalankan aksi konsumen harga dan ukur keuntungan bersih sesudah biaya swap dan pengembalian harga; bandingkan dengan kontrol yang menjalankan aksi yang sama tanpa gerakan harga, dan dengan varian yang memisahkan gerakan dan aksi ke blok berbeda untuk melihat apakah TWAP/agregat menolaknya.
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah validasi berlapis atas setiap jawaban oracle sebelum dipakai untuk pricing atau likuidasi: dokumentasi Chainlink menunjukkan `latestRoundData` pada AggregatorV3Interface mengembalikan `updatedAt` dan `answeredInRound` bersama jawabannya, sehingga kontrak konsumen dapat dan harus menolak jawaban yang basi, belum lengkap, atau bernilai tidak wajar sebelum menggunakannya; khusus di L2, dokumentasi Chainlink tentang L2 Sequencer Uptime Feeds mewajibkan konsumen memeriksa feed status sequencer, melakukan revert selama sequencer down, dan memberlakukan grace period setelah sequencer pulih (contoh resmi memakai GRACE_PERIOD_TIME = 3600 detik) sebelum mempercayai harga lagi, khusus untuk mencegah likuidasi yang tidak adil akibat harga basi. Lapisan pendukungnya adalah batas kewajaran harga (min/max bounds) dan mode jeda: ketika validasi gagal, jalur aman adalah menghentikan fungsi yang bergantung pada harga itu — bukan memakai harga terakhir — sehingga dampak harga yang salah dibatasi pada penundaan layanan, bukan pada likuidasi atau mint yang salah harga. Dalam laporan, auditor memeriksa dan membuktikan di kode target: apakah `updatedAt`/`answeredInRound` benar-benar divalidasi terhadap heartbeat feed, apakah pemeriksaan sequencer uptime dan grace period diterapkan pada deployment L2, apakah `decimals` dibaca dari feed dan bukan diasumsikan, dan apakah ada bounds serta jalur pause — ketiadaan validasi ini dilaporkan sebagai temuan pertahanan meskipun belum ada eksploitasi yang ditunjukkan.

### 4. Siklus hidup & logika state protokol
- **Permukaan:**kontrak inti.
- **Bentuk umum:**transisi state melompati syarat; klaim ganda;
  settlement parsial; batas waktu/fase tidak konsisten antar-fungsi.
- **Severity:**Sedang–Kritis. Naik: keuntungan tak sah atau
  kerugian lintas posisi. Turun: efek terbatas dan reversibel.
- **Bukti minimum:**diagram transisi ringkas, state awal/akhir,
  aturan (dari spec target sendiri) yang dilanggar, penerima dan
  besaran dampak.
- **Alur uji:**1) Gambar mesin state dari spec: state, transisi
  sah, siapa boleh memicu, syaratnya. 2) Untuk tiap transisi, coba
  lompatan (panggil langkah N+1 tanpa N), pengulangan (klaim dua
  kali), dan pembalikan (aksi sesudah state terminal). 3) Uji flag
  penanda (claimed/settled/latched): apakah ia dipasang sebelum atau
  sesudah efek, dan apakah jalur gagal/retry membersihkannya dengan
  benar. 4) Gabungkan aksi gagal + retry dalam satu transaksi dan
  lihat apakah state perantara yang dibutuhkan pemilik hilang.
- **Tool:**Foundry (skenario multi-langkah + invariant), Echidna
  untuk eksplorasi urutan transisi.
- **Contoh nyata (wiki):**VouchFaucet kelas 2 (flag claimed tidak
  pernah ditulis → klaim tanpa batas); pola latched-state — aksi
  gagal + retry yang dibundel atomik membuat state latched tidak
  pernah ada di antara transaksi, sehingga jendela amend yang
  didokumentasikan untuk pemilik hilang seluruhnya.
- **Pola terbukti (korpus):**Pola korpus BAC yang relevan ke siklus hidup state: izin/permit yang tersimpan menjadi aktif lagi setelah peran dicabut lalu diberikan kembali ke alamat yang sama, tanpa persetujuan segar — uji setiap transisi cabut → beri-kembali terhadap state yang tersimpan.
- **Cara kerja seharusnya:**Implementasi yang benar memodelkan siklus hidup sebagai mesin state eksplisit: setiap transisi punya prasyarat state yang diperiksa di awal fungsi, flag penanda (claimed, settled, latched) dipasang sebelum efek eksternal dan tidak pernah dipakai ulang untuk dua makna berbeda, dan snapshot periode diambil sebelum aksi yang dirujuknya serta tidak dapat ditimpa setelah periode dimulai. Transisi terminal bersifat final — tidak ada retry, pengulangan, atau rescue yang membuka kembali atau menghapus state final kecuali melalui jalur terdokumentasi dengan hak yang setara. Fungsi helper penghitung periode harus memakai argumen waktu yang diteruskan pemanggilnya, bukan membaca ulang block.timestamp saat ini.
- **Pola berhasil — yang dicari:**Halaman kelas wiki mencatat akar masalah terbanyak kelas ini justru pada transisi state: entry point retry yang permissionless berbagi prasyarat latched yang sama dengan amend khusus owner, sehingga siapa pun dapat memindahkan proteksi keluar dari satu-satunya state tempat owner bisa bertindak (terlihat di 59 laporan), dan fungsi rescue yang memakai ulang flag already-claimed sebagai penanda sweep tanpa pernah membersihkannya sehingga klaim sah berikutnya terkunci (31 laporan). Uji terbukti lain dari halaman yang sama: membundel aksi gagal + retry secara atomik agar state latched tidak pernah ada di antara transaksi dan jendela amend owner hilang, serta transaksi yang mendarat tepat di blok/detik awal periode untuk menimpa snapshot awal periode. Menurut SWC Registry (SWC-116), block.timestamp dan block.number tidak presisi dan dapat digeser penambang dalam batas tertentu, jadi batas fase yang dihitung dari keduanya adalah titik uji pertama.
- **Jalur — Klaim & settlement satu kali (flag claimed/settled):**Seharusnya: Flag penanda dipasang sebelum efek eksternal, satu flag untuk satu makna, dan klaim kedua atas hak yang sama selalu ditolak; tidak ada fungsi lain yang memakai ulang flag itu untuk keperluan berbeda. Pola yang sering terjadi: Fungsi rescue memakai ulang flag already-claimed sebagai penanda sweep tanpa pernah membersihkannya sehingga klaim sah berikutnya terkunci (terlihat di 31 laporan di halaman pelajaran wiki), dan pola dasar VouchFaucet di katalog: flag claimed tidak pernah ditulis sehingga batas klaim tidak pernah ditegakkan. Variasi uji: Di fork: klaim satu hak dua kali berturut-turut dan dari dua akun berbeda; jalankan fungsi rescue/sweep atas akun yang sudah klaim lalu coba klaim sah berikutnya; sinyalnya adalah klaim ganda lolos atau klaim sah tertolak permanen; bandingkan dengan kontrol akun yang belum pernah menyentuh rescue.
- **Jalur — Retry permissionless & jendela amend owner:**Seharusnya: Jalur retry yang boleh dipanggil siapa pun tidak boleh mengubah state keluar dari satu-satunya state tempat owner dapat mengaturan atau membatalkan; owner punya prioritas (jendela eksklusif/cooldown) atas state latched. Pola yang sering terjadi: Entry point retry permissionless berbagi prasyarat latched yang sama dengan amend khusus owner sehingga siapa pun memindahkan proteksi keluar dari jendela amend owner (terlihat di 59 laporan — akar masalah terbanyak di halaman pelajaran wiki); perbaikan yang dicatat adalah memberi owner prioritas atas state latched (30 laporan). Variasi uji: Di fork: bundel aksi yang gagal + retry dalam satu transaksi atomik dan periksa apakah state latched pernah ada di antara transaksi; panggil retry dari akun asing tepat saat proteksi berada di state latched dan coba amend owner sesudahnya; sinyalnya adalah amend owner tidak lagi mungkin; kontrolnya adalah amend yang dilakukan sebelum retry asing disentuh.
- **Jalur — Transisi berbatas waktu & snapshot periode:**Seharusnya: Batas fase dan snapshot dihitung dari argumen waktu yang diteruskan pemanggil dan dari nilai yang dibekukan saat periode mulai; snapshot awal periode tidak dapat ditimpa oleh transaksi yang mendarat di blok/detik pertama periode berikutnya. Pola yang sering terjadi: Helper since-epoch membaca block.timestamp saat ini alih-alih argumen timestamp yang diteruskan (terlihat di 27 laporan); snapshot yang diambil sesudah aksi yang dirujuknya sehingga jumlah terhitung selalu nol (29 laporan); dan block.timestamp/block.number sendiri tidak presisi serta dapat digeser penambang dalam batas tertentu (SWC-116 di SWC Registry). Variasi uji: Di fork: kirim transaksi yang mendarat tepat di blok/detik pergantian periode dan periksa apakah snapshot awal periode tertimpa dan apakah pencarian periode bersifat inklusif; panggil fungsi periode dengan argumen waktu lampau lalu bandingkan hasil helper terhadap perhitungan manual dari argumen itu; geser timestamp blok dalam toleransi penambang dan uji apakah batas fase/likuidasi berubah keputusannya.
- **Jalur — Urutan transisi & state terminal:**Seharusnya: Mesin state menolak lompatan (langkah N+1 tanpa N), pengulangan langkah yang sudah final, dan pembalikan sesudah state terminal; state terminal hanya bisa dibuka kembali lewat jalur terdokumentasi dengan hak setara. Pola yang sering terjadi: Deposit diterima saat entitas berada di state yang sedang dihancurkan/ditutup (terlihat di 4 laporan pada checklist wiki) dan aktivasi ulang fungsi yang sudah aktif mereset timestamp masa tenggangnya (2 laporan). Variasi uji: Di fork: untuk tiap pasangan transisi, panggil langkah lanjutan tanpa langkah awal, panggil ulang langkah yang sudah selesai, dan panggil aksi normal sesudah state terminal dicapai; siapkan state perantara lewat jalur yang sah lalu potong dengan jalur alternatif (rescue, retry, admin) dan amati apakah asumsi urutan runtuh; kontrolnya adalah urutan resmi dari dokumentasi target.
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah merancang state machine protokol dengan asumsi bahwa atribut blok tidak presisi dan tidak acak: SWC Registry (SWC-116) mencatat `block.timestamp` dan `block.number` dapat digeser miner dalam batas tertentu, sehingga logika yang sensitif terhadap waktu tidak boleh bergantung pada ketepatan detik dan nilai kritis sebaiknya bersumber dari oracle; untuk keacakan, SWC-120 melarang penggunaan `blockhash`, `block.timestamp`, atau `block.difficulty` sebagai sumber randomness karena semuanya dikendalikan miner, dan mengarahkan ke sumber eksternal yang hasilnya diverifikasi kriptografis on-chain seperti Chainlink VRF atau ke skema commitment. Lapisan pendukungnya datang dari Trail of Bits building-secure-contracts: state machine sistem harus didokumentasikan secara eksplisit, semua operasi kritikal dicatat lewat event untuk pemantauan pasca-deploy, dan tim menyiapkan rencana respons insiden — sehingga transisi state yang menyimpang dari rancangan terdeteksi sebagai anomali, bukan ditemukan setelah dana hilang. Dalam laporan, auditor merekonstruksi state machine target dari kode, membuktikan transisi mana yang tidak terjaga guard atau bergantung pada timestamp/randomness yang dapat dimanipulasi, dan merekomendasikan penggantian sumber waktu/acak serta pendokumentasian state machine bila rancangan target menyimpang dari panduan Trail of Bits dan SWC Registry tersebut.

### 3. Oracle, pricing & likuidasi
Harga basi tanpa cek staleness; desimal/unit salah; spot pool
dangkal; pricing likuidasi menyimpang dari pasar. **Severity**
Sedang–Kritis; naik bila kerugian bersih layak ekonomi (modal wajar,
pasar nyata), turun bila asumsi modal/pasar tak realistis. **Bukti:**
sumber harga + satuan + waktu, asumsi likuiditas, hasil bersih dan
pihak yang rugi, di fork dengan harga yang bisa dipertahankan.
**Alur:**petakan setiap pembacaan harga (sumber, desimal, round
completeness, timestamp ≠ 0, konsumen hilir); bekukan harga basi /
gerakkan spot pool dangkal dalam modal wajar lalu jalankan aksi yang
dihargai darinya; likuidasi bandingkan fee diterima likuidator vs
yang dipotong dari kolateral peminjam — selisih sering dibayar saldo
bersama; hitung bersih sesudah biaya/modal, nyatakan yang rugi.
Tool: Foundry fork manipulasi oracle/pool, `cast` round data.
Sinyal: liquidation fees 583 laporan, oracle staleness 497; Fei 2021
($800 rb) flash loan lintas fungsi menggerakkan harga+posisi.
Korpus: oracle/integrasi eksternal 90 teknik, manipulasi harga/flash
loan 101 — komposisi lintas protokol bentuk terbayar besar.
Jalur detail: konsumen harga (answer>0, updatedAt vs heartbeat,
`decimals` dibaca, `latestAnswer` tanpa timestamp berbahaya);
oracle freeze & likuidasi diri melewati spread; fee likuidasi >
potongan (11 laporan) dan pengulangan akun underfunded; spot/flash
lintas fungsi; pertahanan Chainlink termasuk L2 sequencer uptime +
grace period, bounds, pause bukan harga terakhir.

### 4. Siklus hidup & logika state protokol
Transisi melompati syarat; klaim ganda; settlement parsial; batas
waktu/fase tak konsisten antar-fungsi. **Severity**Sedang–Kritis;
naik bila keuntungan tak sah/kerugian lintas posisi, turun bila efek
terbatas reversibel. **Bukti:**diagram transisi, state awal/akhir,
aturan spec target yang dilanggar, penerima dan besaran dampak.
**Alur:**gambar mesin state (state, transisi sah, pemicu, syarat);
tiap transisi coba lompatan (N+1 tanpa N), pengulangan (klaim dua
kali), pembalikan sesudah terminal; flag claimed/settled/latched
dipasang sebelum/sesudah efek dan dibersihkan benar saat gagal/retry;
bundel aksi gagal + retry atomik — state perantara yang dibutuhkan
pemilik bisa hilang. Tool: Foundry multi-langkah/invariant, Echidna
urutan transisi.
Sinyal: flag claimed tak pernah ditulis → klaim tanpa batas; retry
permissionless berbagi prasyarat latched dengan amend owner sehingga
jendela amend hilang (59 laporan, akar terbanyak kelas ini); rescue
memakai ulang flag already-claimed mengunci klaim sah (31); permit
tersimpan aktif lagi sesudah peran dicabut→diberikan kembali.
Jalur detail: klaim/settlement satu kali; retry vs jendela amend;
transisi berbatas waktu & snapshot periode (helper membaca
`block.timestamp` bukan argumen, 27; snapshot sesudah aksi = nol, 29;
SWC-116 timestamp/number bisa digeser miner); urutan & state terminal
(deposit ke entitas yang dihancurkan, reaktivasi mereset grace).
Pertahanan: SWC-120 randomness bukan blockhash/timestamp/difficulty
(Chainlink VRF/commitment), state machine terdokumentasi + event.
