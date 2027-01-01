# Web3 detail — Akuntansi & kontrol akses (kelas 1–2)

> Paket: [W3-ACC-01, W3-ACCESS-01](metode-uji.md#routing-paket-ke-kelas)

Detail kelas 1–2 dari `../SKILL.md`: contoh nyata, pola korpus, cara kerja seharusnya, jalur uji lengkap, dan pola pertahanan. Buka saat target menyentuh vault/share/reward atau otoritas/akun Solana.

### 1. Accounting & invarians ekonomi
- **Permukaan:**kontrak inti.
- **Bentuk umum:**konversi share/aset tidak konsisten; pembulatan
  satu arah yang menguntungkan satu pihak; utang/reward salah
  dibukukan; saldo internal menyimpang dari saldo aktual (donasi,
  transfer langsung, fee-on-transfer tidak dihitung).
- **Severity:**Sedang–Kritis. Naik: kehilangan/insolvensi terukur
  dan terakumulasi. Turun: selisih kecil, tidak terakumulasi, tidak
  bisa dipicu ulang. (Aturan firma kami: pembulatan murni maksimal
  Low.)
- **Bukti minimum:**invarian tertulis, nilai harapan vs aktual,
  delta aset/liabilitas terukur di fork, asumsi dan batas rugi.
- **Alur uji:**1) Tulis invarian dari spec (mis. total share × harga
  = total aset; counter internal = saldo nyata). 2) Daftarkan SETIAP
  fungsi yang mengubah salah satu sisi invarian. 3) Untuk tiap fungsi,
  bandingkan counter internal sebelum/sesudah dengan perubahan saldo
  nyata — jalur yang mengubah satu sisi tanpa sisi lain adalah
  kandidat. 4) Uji titik batas: blok/detik persis pergantian periode,
  deposit pertama (vault kosong), jumlah dust, jumlah maksimum.
  5) Buktikan delta di fork dengan run kontrol di sampingnya.
- **Tool:**Foundry (fork + invariant test), Echidna/Medusa untuk
  fuzzing urutan aksi; `cast` untuk memverifikasi counter on-chain.
- **Contoh nyata (wiki):**pola reward accrual (759 laporan sekelas
  ini di halaman kelas) — memanggil checkpoint dua epoch berurutan
  tanpa pendapatan baru membuat jumlah claimable melebihi saldo
  kontrak; pola snapshot periode — snapshot awal periode tertimpa
  tepat di blok mulai periode berikutnya. Di Immunefi: Aurora Engine (2022, $6.000.000 dalam token AURORA, dibayar ke pwning.eth) — cacat yang memungkinkan saldo diciptakan; dan Notional (2022, di atas $1 jt) — kolateral bebas terhitung ganda. Di Immunefi: Port Finance di Solana (2022, ±$630.000) — penarikan tidak seimbang terhadap utang yang tercatat.
- **Pola terbukti (korpus):**Dari korpus kontrak pintar wiki (9.324 laporan): kategori teknik terbesar kedua adalah kesalahan perhitungan harga/saham (112) — inti kelas ini; kategori terbesar adalah validasi & cek akses yang hilang (133, kelas 2). Dua pembayaran Immunefi untuk pola akuntansi murni: pembuatan saldo dari ketiadaan (Aurora) dan penghitungan ganda kolateral (Notional).
- **Cara kerja seharusnya:**Implementasi yang benar menjaga invarian akuntansi yang eksplisit: pada vault, konversi selalu memenuhi shares = aset × totalSupply / totalAset dengan offset virtual dan arah pembulatan yang merugikan pihak yang bertransaksi, bukan vault. Setiap jalur yang memindahkan token keluar — redeem, likuidasi, forced repayment, transfer fee — wajib mengurangi counter internal (saham terdeposit, earmark, utang) dengan jumlah yang sama dalam transaksi yang sama. Saldo internal tidak boleh menyimpang dari saldo token nyata: donasi atau transfer langsung di luar fungsi deposit tidak menciptakan hak klaim, dan biaya yang dapat dikembalikan (refundable) dibukukan sebagai liabilitas sampai posisi ditutup, simetris dengan cadangan sisi negatifnya. Aritmetika memakai checked arithmetic (Solidity ≥0.8 atau SafeMath) sehingga overflow/underflow selalu revert.
- **Pola berhasil — yang dicari:**Halaman kelas Smart contracts bugbounty.wiki mencatat akar masalah yang berulang: fungsi yang mentransfer saham token-yield keluar saat likuidasi dan forced repayment tidak mengurangi variabel akuntansi saham terdeposit internal (terlihat di 27 laporan), snapshot saldo yang diambil sesudah penarikan sehingga jumlah redeem selalu nol (29 laporan), dan biaya price-impact positif yang dibukukan sebagai pendapatan tanpa liabilitas rebate (konteks skew/rebate terlihat di 25 laporan). Dokumentasi ERC-4626 OpenZeppelin memaparkan serangan inflasi depositor pertama: deposit 1 token lalu donasi besar langsung ke vault menggeser harga saham sehingga deposit korban terbulatkan menjadi nol saham; periksa keberadaan virtual shares/offset dan arah pembulatan di setiap konversi. Menurut SWC Registry (SWC-101), aritmetika tanpa SafeMath pada Solidity lama memungkinkan overflow/underflow membungkus nilai saldo — periksa blok unchecked dan perkalian harga × jumlah.
- **Jalur — Deposit & konversi saham (masuk vault):**Seharusnya: Aset yang masuk diukur dari perubahan saldo nyata, lalu saham diterbitkan menurut shares = aset × totalSupply / totalAset dengan offset virtual dan pembulatan yang merugikan depositor, sehingga depositor pertama tidak bisa menggeser harga saham secara berarti. Pola yang sering terjadi: Serangan inflasi depositor pertama (deposit 1 unit lalu donasi besar langsung ke vault membuat deposit korban terbulatkan ke nol saham) dan kesalahan perhitungan harga/saham secara umum — kategori teknik terbesar kedua di korpus kontrak wiki (112 teknik). Variasi uji: Di fork: buat vault kosong, deposit jumlah terkecil dari akun A, donasikan jumlah besar langsung ke alamat vault di luar fungsi deposit, lalu deposit jumlah normal dari akun B dan bandingkan saham yang diterima B terhadap kontrol tanpa donasi; variasikan urutan (donasi sebelum/sesudah deposit pertama) dan amati harga saham per unit bergerak atau tidak.
- **Jalur — Jalur keluar yang memindahkan token (redeem, likuidasi, forced repayment, transfer fee):**Seharusnya: Setiap fungsi yang memindahkan token keluar mengurangi counter internal yang bersesuaian (saham terdeposit, earmark, total) dengan jumlah yang sama dalam transaksi yang sama, tanpa kecuali jalur paksa. Pola yang sering terjadi: Fungsi likuidasi dan forced repayment memindahkan saham token-yield keluar tanpa mengurangi variabel akuntansi saham terdeposit internal (terlihat di 27 laporan di halaman pelajaran wiki); perbaikan yang paling sering dicatat program adalah mengurangi counter global pada semua jalur keluar termasuk transfer fee (34 laporan). Variasi uji: Di fork: catat counter internal sebelum dan sesudah masing-masing jalur keluar (redeem normal sebagai kontrol, lalu likuidasi dan forced repayment atas posisi yang sama); sinyalnya adalah counter tidak turun sebesar token yang keluar; ulangi jalur paksa beberapa kali dan ukur selisih kumulatif terhadap saldo nyata kontrak.
- **Jalur — Akruan reward & klaim berkala:**Seharusnya: Reward hanya terakru atas periode yang benar-benar berjalan dan atas stake yang masih aktif; checkpoint mencatat titik akruan terakhir per pengguna dan klaim tidak pernah membayar periode sesudah keluar atau melebihi saldo reward kontrak. Pola yang sering terjadi: Klaim dibayar untuk periode sesudah delegasi/unstake berakhir (terlihat di 14 laporan), jumlah unstake yang masih pending ikut terbaca sebagai kelebihan yang bisa didistribusikan (10 laporan), dan sisa token dari klaim dengan data swap kustom berakhir di tempat yang salah (7 laporan) — semua dari konteks reward accrual di halaman pelajaran wiki. Variasi uji: Klaim reward sampai akhir periode delegasi, majukan waktu beberapa periode di fork, lalu klaim lagi dari akun yang sama dan periksa apakah periode pasca-keluar tetap dibayar; siapkan dua akun staking, mulai unstake dari satu akun, lalu panggil fungsi distribusi dan bandingkan dengan kontrol satu akun; klaim dalam token native dengan data swap yang membagi keluaran dan telusuri ke mana sisa token pergi.
- **Jalur — Pembukuan biaya refundable & settlement epoch:**Seharusnya: Biaya price-impact positif yang masih bisa dikembalikan dibukukan sebagai liabilitas sampai posisi ditutup, simetris dengan cadangan sisi negatif, dan settlement epoch memakai snapshot/checkpoint yang tidak dapat ditimpa sesudah periode dimulai. Pola yang sering terjadi: Biaya refundable dibukukan sebagai pendapatan sehingga NAV menggembung dan penebus awal keluar dengan harga berisi uang yang masih terutang sebagai rebate (konteks skew/rebate terlihat di 25 laporan; pola membawa VPI refundable sebagai liabilitas adalah perbaikan di 28 laporan); checkpoint total-assets berkunci timestamp dipakai bersama oleh komitmen kapasitas dan batas payout (31 laporan). Variasi uji: Buka posisi yang membayar biaya price-impact positif tepat sebelum batas epoch, settle epoch, redeem saham pada NAV sesudah settlement, lalu tutup posisi dan klaim rebate-nya — ukur apakah pool kekurangan dana dibanding kontrol yang menutup posisi sebelum redeem; kirim transaksi yang mendarat tepat di blok/detik pergantian periode dan periksa apakah snapshot awal periode tertimpa.
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah membuat invarians akuntansi tidak bisa dilanggar oleh aritmetika maupun oleh urutan deposit: seluruh operasi aritmetika memakai pustaka safe-math yang teruji dan diterapkan konsisten di semua jalur (SWC Registry, SWC-101), dan untuk vault ERC-4626 dokumentasi OpenZeppelin menunjukkan pertahanan spesifik terhadap serangan inflasi share — decimals offset plus virtual shares/virtual assets di dalam exchange rate membuat serangan tidak pernah menguntungkan karena kerugian penyerang selalu minimal sebesar deposit korban bahkan pada offset 0, sementara pembulatan pada deposit diarahkan membulat ke bawah demi keuntungan vault. Lapisan pendukungnya adalah pencatatan event untuk semua operasi kritikal dan pemantauan kontrak pasca-deploy dengan rencana respons insiden, sebagaimana ditekankan Trail of Bits dalam building-secure-contracts, sehingga pelanggaran invarians (misalnya total aset tidak lagi cocok dengan total share) terdeteksi dari log sebelum menjadi kebocoran besar. Dalam laporan, auditor membuktikan ada atau tidaknya: penggunaan safe-math/library yang konsisten, keberadaan virtual shares/decimals offset dan arah pembulatan yang menguntungkan vault pada implementasi ERC-4626 target, serta invarians akuntansi yang dinyatakan eksplisit dan teruji — ketiadaan salah satunya dilaporkan sebagai celah pertahanan, bukan sekadar catatan gaya kode.

### 2. Kontrol akses & validasi akun
- **Permukaan:**kontrak/program inti.
- **Bentuk umum:**pemeriksaan role absen; signer/owner salah;
  relasi akun/PDA tidak divalidasi (Solana: account substitution);
  otoritas delegasi melampaui mandat.
- **Severity:**Sedang–Kritis. Naik: pengguna biasa bisa mengubah
  custody/konfigurasi inti. Turun: role pelaku memang sudah punya
  kuasa setara (admin-required maksimal Low menurut aturan kami).
- **Bukti minimum:**matriks otoritas (siapa boleh apa), lokasi check
  yang hilang, identitas/role uji, perubahan state yang seharusnya
  ditolak — terbukti di fork.
- **Alur uji:**1) Bangun ledger permukaan callable: setiap fungsi
  eksternal/publik + siapa yang boleh memanggilnya menurut spec.
  2) Untuk tiap fungsi, panggil dari alamat tanpa role di fork —
  catat yang tidak revert. 3) Pada Solana: substitusi tiap akun
  dengan akun bertipe sama milik penyerang; periksa owner/signer/
  relasi PDA satu per satu. 4) Periksa callback & initializer sebagai
  publik sampai terbukti sebaliknya. 5) Bedakan "callable" dari
  "temuan": hanya perubahan state/custody tanpa hak yang dihitung.
- **Tool:**Foundry (multi-aktor fork test), Slither (detektor
  access-control sebagai lead), `cast` untuk membaca role on-chain.
- **Contoh nyata (wiki):**VouchFaucet — fungsi claimTokens tidak
  memperbarui mapping claimedTokens sehingga batas maxClaimable tidak
  pernah ditegakkan; siapa pun mengklaim jumlah sembarang sampai
  kontrak terkuras (contoh pemula di jalur baca kelas ini — akar
  masalahnya di kelas 4, penegakannya di kelas ini). Di Immunefi: Redacted Cartel (2022, $560.000) — mekanisme persetujuan kustom yang bisa disalahgunakan.
- **Pola terbukti (korpus):**Pola korpus kontrak menempatkan manipulasi izin/allowance di kelompok otorisasi yang sama dengan kelas 1; di Immunefi, kasus persetujuan kustom pernah dibayar $560.000 (Redacted Cartel, 2022).
- **Cara kerja seharusnya:**Implementasi yang benar menegakkan matriks otoritas yang lengkap: setiap fungsi yang memindahkan dana, mengubah konfigurasi, atau menulis state kritis dibatasi pemeriksaan role pada msg.sender (bukan tx.origin), dan fungsi sekeluarga (sibling) menerima penjagaan yang sama — tidak ada jalur administratif yang tertinggal tanpa modifier. Inisialisasi hanya berjalan satu kali, dan fungsi yang dimaksudkan sebagai constructor tidak terekspos sebagai fungsi runtime biasa yang dapat dipanggil ulang oleh siapa pun. Di Solana, setiap akun yang diteruskan pengguna divalidasi owner programnya, status signer, dan relasi PDA/seeds terhadap akun lain sebelum state dibaca atau ditulis.
- **Pola berhasil — yang dicari:**Menurut SWC Registry (SWC-105), bentuk yang berulang adalah penarikan tanpa kontrol akses dan modifier yang hilang pada satu fungsi dalam keluarga yang sama — contoh registri menunjukkan fungsi penambah owner tanpa modifier onlyOwner di samping fungsi lain yang terjaga, sehingga siapa pun dapat mengangkat dirinya menjadi owner lalu menguras dana. SWC-115 dan dokumentasi keamanan Solidity sama-sama melarang otorisasi berbasis tx.origin: akun yang berwenang dapat dipancing memanggil kontrak jahat dan pemeriksaan tx.origin tetap lolos, jadi kehadiran tx.origin sebagai penjaga adalah temuan itu sendiri. Halaman kelas wiki mencatat laporan Solana berpusat pada validasi kepemilikan akun dan posisi yang hilang, bukan pada aritmetika — pada target Anchor, substitusi akun bertipe sama milik penyerang adalah uji pertama.
- **Jalur — Pemanggilan fungsi administratif & fungsi sekeluarga (sibling):**Seharusnya: Setiap fungsi yang memindahkan dana, mengubah konfigurasi, atau menulis state kritis diperiksa role-nya pada msg.sender, dan penjagaan yang sama berlaku untuk seluruh keluarga fungsi yang menyentuh state yang sama. Pola yang sering terjadi: Modifier hilang pada satu fungsi dalam keluarga yang terjaga — bentuk kanonis SWC-105 (penarikan/penambahan owner tanpa kontrol akses) di SWC Registry; kategori validasi & cek akses yang hilang adalah kategori teknik terbesar korpus kontrak wiki (133 teknik). Variasi uji: Di fork: bangun daftar semua fungsi eksternal/publik, panggil satu per satu dari alamat tanpa role, dan catat yang tidak revert; untuk tiap fungsi yang terjaga, panggil sibling-nya (fungsi lain yang menulis variabel yang sama) dari alamat yang sama sebagai perbandingan; sinyalnya adalah perubahan state atau saldo dari pemanggil tanpa hak.
- **Jalur — Otorisasi berbasis identitas pemanggil:**Seharusnya: Keputusan otorisasi selalu didasarkan pada msg.sender yang terverifikasi rantai panggilan, tidak pernah pada tx.origin, karena kontrak perantara tidak boleh mewarisi hak akun yang memanggilnya. Pola yang sering terjadi: Otorisasi berbasis tx.origin (SWC-115 di SWC Registry): akun berwenang dipancing memanggil kontrak jahat dan pemeriksaan tetap lolos karena tx.origin tetap menunjuk akun korban. Variasi uji: Di fork: panggil fungsi terjaga langsung dari akun berwenang (kontrol, harus lolos), lalu panggil lagi melalui kontrak perantara jahat yang mem-forward panggilan dari akun yang sama; bila jalur perantara ikut lolos pada fungsi yang seharusnya hanya untuk pemanggil langsung tertentu, identitas yang dipakai salah; amati juga fungsi yang membedakan keduanya secara tidak konsisten.
- **Jalur — Validasi akun & relasi pada Solana (Anchor):**Seharusnya: Setiap akun yang diteruskan pengguna divalidasi owner programnya, status signer, dan relasi PDA/seeds terhadap akun lain sebelum state dibaca atau ditulis; posisi dan saldo diambil dari akun yang terbukti milik program dan pengguna yang benar. Pola yang sering terjadi: Laporan Solana berpusat pada validasi kepemilikan akun dan posisi yang hilang, bukan pada aritmetika (klaster yang dicatat halaman pelajaran wiki mulai 2024). Variasi uji: Di test lokal/fork: substitusikan satu per satu akun pada instruksi dengan akun bertipe sama milik penyerang (owner berbeda, signer berbeda, PDA dari seeds berbeda) dan jalankan instruksi yang sama; sinyalnya adalah instruksi tetap sukses atau state terbaca dari akun substitusi; bandingkan dengan kontrol memakai akun yang sah persis seperti yang dibangun klien resmi.
- **Jalur — Pemberian & pencabutan peran (grant/revoke):**Seharusnya: Peran hanya berubah lewat fungsi bergate yang setara dengan peran yang diubah, dan pencabutan peran menonaktifkan seluruh efeknya termasuk izin tersimpan yang melekat pada alamat itu. Pola yang sering terjadi: Fungsi registrasi/administrasi yang dapat dipanggil dengan admin atau implementasi non-default dan menulis state tanpa pemeriksaan setara (terlihat di 2 laporan pada checklist wiki); izin tersimpan yang hidup kembali saat peran diberikan ulang dibahas di kelas 4. Variasi uji: Di fork: panggil fungsi grant/registrasi dari alamat non-admin dengan parameter admin/implementation bukan default, lalu bandingkan event yang terbit dengan state tersimpan; cabut peran dari sebuah alamat, berikan kembali, dan uji apakah izin atau allowance lama yang tersimpan berlaku lagi tanpa persetujuan segar, dengan kontrol alamat yang tidak pernah memegang peran itu.
- **Pola pertahanan (sudut auditor):**Pertahanan utama kelas ini adalah kontrol akses berbasis peran yang ketat: dokumentasi AccessControl OpenZeppelin menetapkan pola role-based access control dengan modifier `onlyRole` dan prinsip least privilege — setiap fungsi sensitif hanya dapat dipanggil peran yang memang membutuhkannya — disertai Ownable2Step agar transfer kepemilikan mensyaratkan penerimaan oleh pemilik baru, dan AccessControlDefaultAdminRules yang membatasi hanya ada satu admin default dengan transfer dua langkah yang tertunda; untuk penarikan dana, SWC Registry (SWC-105) menegaskan withdrawal hanya boleh terpicu oleh pihak yang berwenang sesuai spesifikasi, dan SWC-115 melarang otorisasi berbasis `tx.origin` — yang benar adalah `msg.sender`, karena `tx.origin` tetap bernilai pengirim awal ketika akun sah terpancing memanggil kontrak jahat. Lapisan pendukungnya bersifat tata kelola dan deteksi: OpenZeppelin menyediakan TimelockController agar perubahan oleh admin berlaku setelah jeda sehingga pengguna dapat keluar sebelum perubahan berlaku, dan event RoleGranted/RoleRevoked dari AccessControl dapat dimonitor off-chain untuk mendeteksi pemberian peran yang tidak wajar. Dalam laporan, auditor memetakan setiap fungsi state-changing ke peran yang menjaganya, membuktikan apakah DEFAULT_ADMIN_ROLE dipegang satu pihak tanpa timelock, apakah ada fungsi penarikan atau mint yang tidak terjaga, dan apakah `tx.origin` dipakai untuk otorisasi — lalu merekomendasikan migrasi ke RBAC OpenZeppelin dengan admin di belakang timelock bila kontrol itu absen di target.

### 1. Accounting & invarians ekonomi
Konversi share/aset tidak konsisten; pembulatan satu arah; utang/
reward salah dibukukan; saldo internal menyimpang dari saldo aktual
(donasi, transfer langsung, fee-on-transfer tidak dihitung).
**Severity**Sedang–Kritis; naik bila kehilangan/insolvensi terukur
dan terakumulasi, turun bila selisih kecil tak terakumulasi/tak bisa
dipicu ulang; pembulatan murni maksimal Low. **Bukti:**invarian
tertulis, harapan vs aktual, delta aset/liabilitas terukur di fork,
asumsi dan batas rugi. **Alur:**tulis invarian dari spec (total
share × harga = total aset; counter internal = saldo nyata); daftar
SETIAP fungsi yang mengubah salah satu sisi; bandingkan counter
sebelum/sesudah vs perubahan saldo nyata — jalur yang mengubah satu
sisi tanpa sisi lain adalah kandidat; uji batas (blok/detik
pergantian periode, deposit pertama/vault kosong, dust, maksimum);
buktikan delta di fork dengan run kontrol. Tool: Foundry invariant,
Echidna/Medusa, `cast`.
Sinyal: reward accrual 759 laporan — checkpoint dua epoch tanpa
pendapatan baru, claimable melebihi saldo; snapshot awal periode
tertimpa di blok berikutnya; Aurora 2022 ($6 jt AURORA) saldo dari
ketiadaan; Notional 2022 (>$1 jt) kolateral terhitung ganda; Port
Finance Solana 2022 (±$630 rb) penarikan tak seimbang vs utang.
Korpus harga/saham 112 teknik (terbesar kedua).
Jalur detail: deposit & inflasi depositor pertama (virtual
shares/offset, arah rounding); jalur keluar (redeem/likuidasi/forced
repayment/transfer fee) tak mengurangi counter (27 laporan);
akruan reward & klaim pasca-keluar; biaya refundable dibukukan
sebagai pendapatan menggembungkan NAV; settlement epoch/checkpoint.

### 2. Kontrol akses & validasi akun
Role absen; signer/owner salah; relasi akun/PDA tak divalidasi
(Solana account substitution); delegasi melampaui mandat.
**Severity**Sedang–Kritis; naik bila pengguna biasa mengubah
custody/konfigurasi inti; admin-required maksimal Low. **Bukti:**
matriks otoritas, lokasi check hilang, identitas/role uji, perubahan
state yang seharusnya ditolak terbukti di fork. **Alur:**ledger
callable (setiap fungsi eksternal/publik + siapa boleh menurut spec);
panggil tiap fungsi dari alamat tanpa role, catat yang tak revert;
Solana substitusi tiap akun dengan akun bertipe sama milik penyerang
(owner/signer/PDA satu per satu); callback & initializer dianggap
publik sampai terbukti sebaliknya; callable ≠ temuan — hanya
perubahan state/custody tanpa hak yang dihitung. Tool: Foundry
multi-aktor, Slither lead, `cast` role.
Sinyal: VouchFaucet `claimTokens` tak memperbarui `claimedTokens`
sehingga batas tak ditegakkan (akar kelas 4); Redacted Cartel 2022
($560 rb) persetujuan kustom; korpus validasi/cek akses hilang 133
teknik (terbesar), manipulasi izin/allowance sekelompok otorisasi.
Jalur detail: fungsi administratif & sibling tanpa modifier
(SWC-105); otorisasi `tx.origin` (SWC-115, yang benar `msg.sender`);
validasi akun Anchor; grant/revoke — registrasi non-default tanpa
cek setara, izin tersimpan hidup lagi sesudah cabut→beri kembali.
