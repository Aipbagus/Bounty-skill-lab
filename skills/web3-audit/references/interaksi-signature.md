# Web3 detail — Interaksi eksternal & signature (kelas 5–6)

> Paket: [W3-CALL-01, W3-SIGN-01](metode-uji.md#routing-paket-ke-kelas)

Detail kelas 5–6 dari `../SKILL.md`: contoh nyata, pola korpus, cara kerja seharusnya, jalur uji lengkap, dan pola pertahanan. Buka saat ada callback/hook/CPI/multicall atau otorisasi bertanda tangan/permit.

### 5. Interaksi eksternal, reentrancy & CPI trust
- **Permukaan:**kontrak/program.
- **Bentuk umum:**callback sebelum state konsisten; pembacaan state
  sementara (read-only reentrancy); target CPI tidak terikat ke
  program yang sah; otoritas signer diteruskan terlalu luas.
- **Severity:**Sedang–Kritis. Naik: perubahan saldo/custody tanpa
  hak. Turun: callback tanpa efek keamanan (callable ≠ temuan).
- **Bukti minimum:**graf panggilan ringkas, batas kepercayaan, titik
  state tidak konsisten, delta akhir di fork.
- **Alur uji:**1) Tandai setiap panggilan eksternal (transfer,
  callback token, CPI, hook) dan state yang belum final pada titik
  itu. 2) Tulis kontrak penyerang yang masuk kembali (reenter) pada
  callback ke fungsi yang sama dan ke fungsi lain yang membaca state
  yang sama. 3) Pada Solana: periksa apakah program id target CPI
  diverifikasi dan apakah signer diteruskan hanya ke yang perlu.
  4) Ukur delta akhir; bandingkan dengan run tanpa reentrancy.
- **Tool:**Foundry (kontrak penyerang + fork), Slither (detektor
  reentrancy sebagai lead awal).
- **Contoh nyata (wiki):**pola reentrancy klaim (65 laporan race di
  halaman kelas Race) — masuk kembali ke fungsi klaim reward selama
  callback transfer token, saat saldo share masih basi, menghasilkan
  reward melebihi hak.
- **Cara kerja seharusnya:**Implementasi yang benar mengikuti pola Checks-Effects-Interactions secara ketat: semua perubahan state internal diselesaikan sebelum panggilan eksternal apa pun (transfer token, callback hook, CPI), sehingga pihak yang dipanggil tidak pernah mengamati atau memanfaatkan state setengah jadi. Fungsi-fungsi yang berbagi saldo yang sama dilindungi kunci reentrancy yang sama, termasuk jalur read-only — fungsi view yang dibaca protokol lain selama callback tidak boleh mengembalikan nilai dari state yang sedang berubah. Di Solana, program id target CPI diverifikasi terhadap program yang sah dan otoritas signer hanya diteruskan ke program yang benar-benar memerlukannya.
- **Pola berhasil — yang dicari:**Menurut SWC Registry (SWC-107), bentuk kanonisnya adalah penarikan yang mengirim Ether sebelum mengurangi kredit pemanggil, sehingga kontrak penerima masuk kembali dan menarik berulang kali; perbaikan yang dicatat registri adalah menyelesaikan perubahan state sebelum panggilan atau memakai kunci reentrancy seperti OpenZeppelin ReentrancyGuard. Dokumentasi keamanan Solidity menambahkan bahwa reentrancy bukan hanya soal transfer Ether — panggilan fungsi apa pun ke kontrak lain dapat memanggil balik, dan kontrak yang dipanggil dapat mengubah state kontrak ketiga yang bergantung padanya, jadi periksa juga reentrancy lintas fungsi dan lintas kontrak. Checklist integrasi token Trail of Bits memperingatkan transfer ERC-777 membawa panggilan eksternal di dalam transfer itu sendiri — hook token yang didukung protokol adalah permukaan reentrancy yang sering lolos karena terlihat seperti transfer biasa.
- **Jalur — Penarikan dengan transfer keluar (callback penerima):**Seharusnya: Semua perubahan state (saldo, kredit, saham) diselesaikan sebelum transfer dikirim, mengikuti Checks-Effects-Interactions, atau fungsi dilindungi kunci reentrancy, sehingga callback penerima hanya melihat state final. Pola yang sering terjadi: Penarikan mengirim Ether/token sebelum mengurangi kredit pemanggil sehingga penerima masuk kembali dan menarik berulang (SWC-107 di SWC Registry; bentuk klaim reward yang masuk kembali selama callback transfer tercatat sebagai pola reentrancy klaim di katalog dari halaman kelas Race wiki). Variasi uji: Di fork: deploy kontrak penerima jahat yang pada callback-nya memanggil kembali fungsi penarikan yang sama, lalu ukur total yang berhasil ditarik terhadap haknya; bandingkan dengan kontrol penerima EOA biasa; variasikan titik masuk kembali (fungsi yang sama vs fungsi lain yang membaca saldo yang sama) dan catat jalur mana yang masih membaca state basi.
- **Jalur — Hook token (ERC-777/Token-2022) sebagai permukaan callback:**Seharusnya: Transfer token ber-hook diperlakukan sebagai panggilan eksternal penuh: state konsisten sebelum transfer, dan keberadaan hook tidak mengubah asumsi keamanan jalur deposit maupun penarikan. Pola yang sering terjadi: Hook tokensReceived/tokensToSend pada token yang didukung memberi penyerang titik masuk kembali di tengah transfer yang terlihat seperti transfer ERC-20 biasa (diperingatkan checklist integrasi token Trail of Bits yang dikutip katalog). Variasi uji: Di fork: pakai token mock ber-hook yang pada hook-nya memanggil kembali fungsi deposit/withdraw protokol, dan token mock yang hook-nya mengubah penerima atau jumlah; bandingkan delta saldo dan counter internal terhadap kontrol token ERC-20 polos dengan jumlah yang sama.
- **Jalur — Read-only reentrancy (fungsi view dibaca protokol lain):**Seharusnya: Fungsi view yang menjadi sumber harga/saldo bagi protokol lain tidak pernah mengembalikan nilai dari state yang sedang berubah di tengah callback; kunci reentrancy mencakup jalur baca yang sensitif. Pola yang sering terjadi: Selama callback, kontrak pihak ketiga membaca harga saham atau nilai tukar dari fungsi view korban yang state-nya setengah jadi, lalu memakai nilai basi itu untuk keputusan bernilai di kontraknya sendiri (bentuk read-only reentrancy dari dokumentasi keamanan Solidity yang dikutip katalog). Variasi uji: Di fork: buat kontrak konsumen yang membaca fungsi view target di tengah callback transfer target, lalu memakai nilai itu untuk aksi bernilai (pinjam/redeem di konsumen); sinyalnya adalah nilai view selama callback berbeda dari nilai sebelum dan sesudah transaksi; kontrolnya adalah konsumen yang membaca view yang sama di luar callback.
- **Jalur — CPI & penerusan signer di Solana:**Seharusnya: Program memverifikasi program id target CPI terhadap program yang sah dan hanya meneruskan otoritas signer ke program yang benar-benar memerlukannya, dengan cakupan sekecil mandat. Pola yang sering terjadi: Target CPI diambil dari akun/input yang diteruskan pengguna tanpa verifikasi program id, dan signer diteruskan terlalu luas sehingga program tujuan dapat bertindak atas nama pengguna di luar instruksi yang dimaksud. Variasi uji: Di test lokal: ganti program id target CPI dengan program jahat milik penyerang yang meniru antarmuka program sah dan jalankan instruksi yang sama; amati apakah CPI tetap dilakukan dan state apa yang berubah; variasikan daftar akun yang diteruskan (tambah/kurangi signer) dan bandingkan dengan kontrol memakai program id resmi dari dokumentasi target.
- **Jalur — Injeksi calldata/ABI & batch (multicall):**Seharusnya: Decoder menolak calldata menyimpang (trailing bytes, bit tinggi kotor pada address/bool/enum, offset/length tak wajar) dan multicall hanya menjalankan sub-aksi yang disetujui, tanpa menyelundupkan approve/permit/transferFrom atau memakai ulang msg.value antar sub-panggilan. Pola yang sering terjadi: Fallback/multicall mengeksekusi selector asing dalam konteks msg.sender yang sama dan batch menyisipkan approval di tengah aksi sah. Variasi uji: Di fork, bandingkan panggilan sah baseline dengan varian trailing calldata, dirty bits, offset menunjuk argumen lain, selector asing, dan batch berisi approve ke spender uji; sinyalnya state berubah di luar aksi yang disetujui. Metode lab s.d. .
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah mendisiplinkan setiap interaksi keluar: SWC Registry (SWC-107) menetapkan pola Checks-Effects-Interactions — semua pemeriksaan dan perubahan state diselesaikan sebelum panggilan eksternal — dilengkapi reentrancy lock seperti ReentrancyGuard dari OpenZeppelin pada fungsi yang tetap harus memanggil keluar; checklist integrasi token Trail of Bits menambahkan bahwa hook transfer ERC-777 pada dasarnya adalah panggilan eksternal ke pihak lain, sehingga transfer token pun harus diperlakukan sebagai permukaan reentrancy, bukan operasi internal yang aman. Lapisan pendukungnya adalah penanganan kegagalan yang eksplisit: SWC-104 mewajibkan nilai balik setiap low-level call diperiksa, karena eksekusi yang berlanjut setelah call gagal adalah sumber korupsi state lanjutan, dan event pada operasi kritikal (per Trail of Bits) memberi jejak untuk mendeteksi pola panggilan ulang yang anomali. Dalam laporan, auditor menelusuri setiap external call, delegatecall, dan transfer token di target, membuktikan apakah urutan CEI dilanggar di titik mana pun, apakah fungsi yang memanggil keluar tidak dilindungi guard, dan apakah ada return value yang dibiarkan — lalu merekomendasikan restrukturisasi CEI plus ReentrancyGuard pada fungsi yang terbukti terbuka.

### 6. Signature, nonce & replay
- **Permukaan:**kontrak, relayer, wallet.
- **Bentuk umum:**domain/chain binding hilang dari tanda tangan;
  nonce tidak dikonsumsi dengan benar; expiry diabaikan; parameter
  penting tidak ikut ditandatangani.
- **Severity:**Sedang–Kritis. Naik: otorisasi aset berlaku ulang
  atau di konteks lain. Turun: aksi yang di-replay memang idempoten.
- **Bukti minimum:**field yang terikat vs tidak terikat, konteks
  validasi, efek tidak terotorisasi yang terbukti.
- **Alur uji:**1) Untuk tiap skema tanda tangan, daftar field yang
  masuk hash: chain id, alamat kontrak, nonce, expiry, semua
  parameter berdampak dana. 2) Putar ulang tanda tangan yang sama:
  dua kali, di chain lain, di kontrak lain, sesudah expiry. 3) Ubah
  satu parameter tak tertandatangani (penerima, jumlah, fee) dan
  lihat apakah verifikasi tetap lolos. 4) Catat efek tiap varian.
- **Tool:**Foundry (vm.sign/vm.addr untuk skenario tanda tangan),
  `cast` untuk memeriksa nonce/domain on-chain.
- **Contoh nyata (wiki):**pola front-running payout bertanda tangan
  (halaman kelas Race) — menyerahkan approval allowance bertanda
  tangan milik pengguna langsung ke vault sebelum transaksi pengguna
  untuk mengonsumsi nonce-nya; dan klaim reward yang bisa di-front-run
  sesudah admin memperbarui merkle root.
- **Pola terbukti (korpus):**Dari halaman kripto wiki (828 teknik): malleability & replay tanda tangan 60, kunci hard-coded 66. Bentuk khas Web3-nya: dua pemisahan field berbeda menghasilkan byte packed yang sama, sehingga satu tanda tangan sah berlaku untuk nilai yang tidak pernah ditandatangani; perbaikan standarnya adalah encoding berawalan panjang atau hash terstruktur, bukan konkatenasi packed.
- **Cara kerja seharusnya:**Otorisasi bertanda tangan yang benar mengikat tanda tangan ke konteks penuhnya: hash yang ditandatangani mencakup chain id dan alamat kontrak verifikator (domain separator ala EIP-712), nonce per penandatangan yang dikonsumsi tepat satu kali saat eksekusi, deadline/expiry yang diperiksa, dan seluruh parameter berdampak dana (jumlah, penerima, token, fee). Verifikasi menolak tanda tangan yang sama diajukan kedua kali, di kontrak lain, atau di chain lain, dan skema encoding tidak memungkinkan dua pemisahan field berbeda menghasilkan byte identik yang sama-sama sah. Perubahan allowance mengikuti pola aman: allowance lama dikonsumsi atau dinolkan sebelum nilai baru berlaku.
- **Pola berhasil — yang dicari:**Menurut SWC Registry (SWC-114), urutan transaksi terlihat di mempool sebelum final, dan bentuk ERC-20 yang didokumentasikan registri adalah spender yang mem-front-run perubahan approve untuk membelanjakan allowance lama dan baru sekaligus (n + m), serta jawaban hadiah yang terlihat di transaksi pending lalu diklaim pihak lain dengan gas lebih tinggi — commit-reveal adalah perbaikan yang disarankan registri. Halaman kelas wiki mencatat klaster 2025 berupa otorisasi mint dan pembayaran yang ditandatangani backend dan diverifikasi oleh signer bersama, dan halaman uji lintas chain-nya mencatat tanda tangan mint yang diterbitkan untuk satu kontrak token diputar ulang di kontrak kedua yang berbagi signer yang sama (terlihat di 2 laporan) — replay lintas kontrak dan lintas chain adalah pemeriksaan pertama kelas ini. Periksa juga parameter berdampak dana yang berada di luar hash: ubah penerima atau jumlah pada payload bertanda tangan dan lihat apakah verifikasi tetap lolos.
- **Jalur — Verifikasi & konsumsi nonce tanda tangan:**Seharusnya: Tanda tangan diverifikasi terhadap domain (chain id + alamat verifikator), nonce per penandatangan dikonsumsi tepat satu kali saat eksekusi, dan pengajuan ulang tanda tangan yang sama selalu ditolak (perlindungan replay adalah entri tersendiri SWC-121 dan verifikasi yang layak SWC-122 di SWC Registry). Pola yang sering terjadi: Otorisasi bertanda tangan yang sama diajukan dua kali dari akun berbeda dan diterima lagi (terlihat di 3 laporan pada checklist wiki); klaster otorisasi mint/pembayaran bertanda tangan backend dengan signer bersama muncul sebagai tema baru 2025 di halaman pelajaran wiki. Variasi uji: Di fork: ambil satu payload + tanda tangan yang sah, eksekusi sekali (kontrol), lalu ajukan byte yang persis sama kedua kali dan dari akun pengaju berbeda; sinyalnya adalah eksekusi kedua lolos atau nonce tidak berubah; periksa nilai nonce on-chain sebelum/sesudah tiap pengajuan.
- **Jalur — Replay lintas kontrak & lintas chain:**Seharusnya: Domain separator mengikat tanda tangan ke satu kontrak dan satu chain; kontrak kedua yang berbagi signer atau skema yang sama tidak dapat memakai ulang tanda tangan dari kontrak pertama. Pola yang sering terjadi: Tanda tangan mint yang diterbitkan untuk satu kontrak token diputar ulang di kontrak kedua yang berbagi signer yang sama (terlihat di 2 laporan pada checklist lintas chain wiki); tanda tangan tidak membawa chain id sehingga sah di chain hasil fork. Variasi uji: Di fork dua chain/kontrak: terbitkan tanda tangan untuk kontrak A, ajukan byte yang sama ke kontrak B yang berbagi signer, dan ke kontrak yang sama di chain id berbeda; ubah satu komponen domain (alamat verifikator, chain id) saat membangun ulang payload dan amati verifikasi mana yang tetap lolos; kontrolnya adalah pengajuan pada kontrak dan chain asal.
- **Jalur — Parameter berdampak dana di dalam vs di luar hash:**Seharusnya: Seluruh parameter yang menggerakkan dana (jumlah, penerima, token, fee, expiry) berada di dalam hash yang ditandatangani, dan encoding tidak memungkinkan dua pemisahan field berbeda menghasilkan byte identik. Pola yang sering terjadi: Dua pemisahan field berbeda menghasilkan byte packed yang sama sehingga satu tanda tangan berlaku untuk nilai yang tidak pernah ditandatangani (tabrakan hash argumen panjang variabel adalah SWC-133; malleability tanda tangan SWC-117; kategori malleability & replay menyumbang 60 teknik di halaman kripto wiki yang dikutip katalog); expiry yang tidak ditegakkan: tanda tangan mint tetap berlaku sesudah masa berlakunya lewat (terlihat di 2 laporan pada checklist wiki). Variasi uji: Di fork: ambil payload bertanda tangan yang sah, ubah satu parameter di luar dugaan hash (penerima, jumlah, alamat refund/fee) tanpa mengubah tanda tangan dan ajukan; susun dua pemisahan field berbeda yang menghasilkan byte packed identik dan uji keduanya; majukan waktu melewati expiry yang tertulis lalu ajukan tanda tangan lama; sinyalnya adalah salah satu varian tetap dieksekusi.
- **Jalur — Perubahan allowance bertanda tangan (approve/permit):**Seharusnya: Allowance lama dikonsumsi atau dinolkan sebelum nilai baru berlaku, dan urutan transaksi yang terlihat di mempool tidak memberi spender kesempatan membelanjakan allowance lama dan baru sekaligus. Pola yang sering terjadi: Spender mem-front-run perubahan approve untuk membelanjakan allowance lama dan baru sekaligus (n + m) — bentuk ERC-20 dari ketergantungan urutan transaksi SWC-114 di SWC Registry; katalog juga mencatat pola menyerahkan approval bertanda tangan milik pengguna langsung ke vault untuk mengonsumsi nonce-nya lebih dulu. Variasi uji: Di fork: siapkan allowance awal n dari pemilik ke spender, terbitkan perubahan allowance ke m, lalu dari sisi spender belanjakan n sebelum transaksi perubahan mendarat dan m sesudahnya dalam urutan mempool yang diatur; ukur total yang berhasil dibelanjakan terhadap kontrol perubahan allowance yang dilakukan lewat pola nolkan-dulu; amati juga apakah nonce permit ikut terpakai oleh pengajuan pihak ketiga.
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah membuat setiap tanda tangan hanya berlaku satu kali, untuk satu pesan, di satu kontrak: SWC Registry (SWC-121) menetapkan kontrak menyimpan hash setiap pesan yang sudah diproses dan hanya memproses pesan yang belum pernah tercatat, memasukkan alamat kontrak pemroses ke dalam hash pesan, dan tidak pernah membangun hash pesan dengan menyertakan tanda tangannya; aturan terakhir itu diperkuat SWC-117 tentang signature malleability — karena nilai v, r, s dapat diubah menjadi tanda tangan lain yang tetap valid lewat `ecrecover`, keunikan tidak boleh digantungkan pada byte tanda tangan, melainkan pada hash pesannya. Untuk risiko race pada allowance, SWC-114 menunjukkan perbaikan berupa field nilai-saat-ini yang diharapkan, atau pola menurunkan approval ke nol terlebih dahulu sebelum diubah (safe-approve). Lapisan pendukungnya adalah pencatatan nonce/hash terpakai yang dapat diaudit on-chain dan event pada setiap eksekusi berbasis tanda tangan, sehingga upaya replay terdeteksi dari pola penolakan dan riwayat eksekusi. Dalam laporan, auditor membuktikan di target: apakah ada registry pesan-terproses atau nonce yang monoton, apakah domain hash mengikat alamat kontrak (dan idealnya chain), apakah tanda tangan ikut masuk ke hash yang dipakai untuk uji keunikan, dan apakah jalur approve rawan race — ketiadaannya dilaporkan sebagai temuan replay/malleability dengan rekomendasi mengikuti pola perbaikan SWC-121 dan SWC-117.

### 5. Interaksi eksternal, reentrancy & CPI trust
Callback sebelum state konsisten; read-only reentrancy; target CPI
tak terikat program sah; signer diteruskan terlalu luas.
**Severity**Sedang–Kritis; naik bila saldo/custody berubah tanpa hak;
callback tanpa efek keamanan bukan temuan. **Bukti:**graf panggilan,
batas kepercayaan, titik state tak konsisten, delta akhir di fork.
**Alur:**tandai panggilan eksternal (transfer, callback token, CPI,
hook) dan state belum final di titik itu; kontrak penyerang reenter
ke fungsi sama dan fungsi lain pembaca state sama; Solana periksa
program id CPI dan cakupan signer; ukur delta vs run tanpa
reentrancy. Tool: Foundry kontrak penyerang + fork, Slither lead.
Sinyal: reentrancy klaim reward selama callback transfer saat saldo
share basi (65 laporan race); SWC-107 kirim Ether sebelum kurangi
kredit; reentrancy lintas fungsi/kontrak; hook ERC-777 di dalam
transfer (checklist token Trail of Bits).
Jalur detail: penarikan callback penerima (CEI/ReentrancyGuard);
hook ERC-777/Token-2022; read-only reentrancy view dibaca protokol
lain; CPI & signer Solana; injeksi calldata/ABI & multicall
(trailing bytes, dirty bits, offset, selector asing, batch
approve/permit/transferFrom, `msg.value` dipakai ulang; lab
). Pertahanan: CEI, guard termasuk jalur baca sensitif,
SWC-104 nilai balik low-level call diperiksa.

### 6. Signature, nonce & replay
Domain/chain binding hilang; nonce tak dikonsumsi benar; expiry
diabaikan; parameter penting tak ditandatangani. **Severity**
Sedang–Kritis; naik bila otorisasi aset berlaku ulang/di konteks
lain, turun bila aksi replay memang idempoten. **Bukti:**field
terikat vs tidak, konteks validasi, efek tak terotorisasi terbukti.
**Alur:**daftar field masuk hash (chain id, kontrak, nonce, expiry,
semua parameter berdampak dana); putar ulang tanda tangan sama dua
kali, chain lain, kontrak lain, sesudah expiry; ubah satu parameter
tak tertandatangani (penerima/jumlah/fee); catat efek tiap varian.
Tool: Foundry `vm.sign`/`vm.addr`, `cast` nonce/domain.
Sinyal: front-run approval bertanda tangan mengonsumsi nonce korban;
klaim reward di-front-run sesudah merkle root diperbarui; korpus
kripto wiki 828 teknik — malleability & replay 60, kunci hard-coded
66; dua pemisahan field menghasilkan byte packed sama (perbaikan
encoding berawalan panjang/hash terstruktur); klaster 2025 otorisasi
mint/pembayaran backend signer bersama, replay lintas kontrak (2).
Jalur detail: verifikasi & konsumsi nonce (SWC-121/122); replay
lintas kontrak/chain; parameter di luar hash, tabrakan packed
SWC-133, malleability SWC-117, expiry tak ditegakkan; approve/permit
race n+m SWC-114 (safe-approve/commit-reveal). Pertahanan: registry
hash pesan terproses, alamat verifikator+chain di domain EIP-712,
keunikan pada hash pesan bukan byte tanda tangan.
