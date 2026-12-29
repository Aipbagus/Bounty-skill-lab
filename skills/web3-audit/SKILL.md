---
name: web3-audit
description: >-
  Audit smart contract/program: akuntansi, akses, oracle, signature, upgrade, bridge, token. Muat saat target web3.
---

# Arena Web3

Metode uji kontrak hidup di Fase 3 `../hunt-methodology/SKILL.md` paket ini; berkas ini
katalog kelas web3-nya. Detail tiap kelas — contoh, korpus, cara
seharusnya, jalur uji lengkap, pertahanan — di berkas detail di
akhir; buka kelas yang disentuh target sebelum mengujinya.

Kategori volume/nilai tertinggi profil kami. Wiki mengumpulkan bug
Web3 dalam "Smart contract vulnerabilities" (9.324 laporan disclosed,
tren ×4,1, pangsa terbaru tertinggi; dibaca 4 Des 2026) tanpa rincian
bounty representatif; di sini dipecah 10 kelas kerja. Severity skala
venue (Critical/High/Medium/Low) + kehilangan dana **direct /
indirect / none**, selalu dinyatakan, tak melebihi bukti PoC. Contoh
disclosed pola untuk dipelajari, bukan disalin.

## Permukaan

1. **Kontrak/program inti** — EVM (Solidity), Solana (Rust/Anchor):
   vault, lending, AMM, staking, token.
2. **Komposisi & dependensi ekonomi** — oracle, pricing, likuidasi,
   asumsi token, integrasi antarprotokol.
3. **Governance, admin & upgrade** — inisialisasi, peran, timelock,
   migrasi, storage layout, jalur darurat.
4. **Bridge & messaging lintas domain** — asal pesan, finalitas,
   replay, pemetaan aset.
5. **Off-chain protokol** — relayer, keeper, indexer, signer, backend
   dApp: otorisasi API/signing dinilai kacamata Web/API; wallet klien
   di arena aplikasi.

Metode: deviasi-spesifikasi — bekukan pin → baca spec/ADR/invarian
target → tulis invarian → periksa SETIAP situs tulis per invarian →
telusuri aliran nilai ke batas terukur. Wiki sama: *"Start with the
invariant… list every function that can change one side. The bug is
almost always a path that changes the real balance or the stored
value without the matching update."* Modul Uji Adversarial dan
gerbang Fase 5 (Gate 8/8X/9) tetap berlaku penuh.

**Tool dasar:** Foundry (`forge test` fork lokal, `cast` state),
Slither (lead, bukan bukti), Echidna/Medusa (fuzz invarian stateful
multi-aktor, gerbang harness Fase 5). PoC selalu fork lokal, tak
pernah mainnet/testnet publik.

Kelas 1, 2, 4 rumah deviasi-spesifikasi: kandidat kuat lahir dari
invarian dilanggar, bukan pola permukaan. Sebelum memaketkan: Gate 8
tracker repo target, 8X prior-art ekosistem, 9 deprecation versi
persis ini; spam closure BOB/Beefy lahir dari gerbang terlambat. Dana
terdampak dari saldo/posisi yang benar-benar terekspos, berlapis
(terkunci pada saldo hari ini vs total vault), cek kesegaran
aktivitas — vault besar mati ≠ vault hidup.

## Kelas

### 1. Accounting & invarians ekonomi
Konversi share/aset tidak konsisten; pembulatan satu arah; utang/
reward salah dibukukan; saldo internal menyimpang dari saldo aktual
(donasi, transfer langsung, fee-on-transfer tidak dihitung).
**Severity** Sedang–Kritis; naik bila kehilangan/insolvensi terukur
dan terakumulasi, turun bila selisih kecil tak terakumulasi/tak bisa
dipicu ulang; pembulatan murni maksimal Low. **Bukti:** invarian
tertulis, harapan vs aktual, delta aset/liabilitas terukur di fork,
asumsi dan batas rugi. **Alur:** tulis invarian dari spec (total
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
**Severity** Sedang–Kritis; naik bila pengguna biasa mengubah
custody/konfigurasi inti; admin-required maksimal Low. **Bukti:**
matriks otoritas, lokasi check hilang, identitas/role uji, perubahan
state yang seharusnya ditolak terbukti di fork. **Alur:** ledger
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

### 3. Oracle, pricing & likuidasi
Harga basi tanpa cek staleness; desimal/unit salah; spot pool
dangkal; pricing likuidasi menyimpang dari pasar. **Severity**
Sedang–Kritis; naik bila kerugian bersih layak ekonomi (modal wajar,
pasar nyata), turun bila asumsi modal/pasar tak realistis. **Bukti:**
sumber harga + satuan + waktu, asumsi likuiditas, hasil bersih dan
pihak yang rugi, di fork dengan harga yang bisa dipertahankan.
**Alur:** petakan setiap pembacaan harga (sumber, desimal, round
completeness, timestamp ≠ 0, konsumen hilir); bekukan harga basi /
gerakkan spot pool dangkal dalam modal wajar lalu jalankan aksi yang
dihargai darinya; likuidasi bandingkan fee diterima likuidator vs
yang dipotong dari kolateral peminjam — selisih sering dibayar saldo
gabungan; hitung bersih sesudah biaya/modal, nyatakan yang rugi.
Tool: Foundry fork manipulasi oracle/pool, `cast` round data.
Sinyal: liquidation fees 583 laporan, oracle staleness 497; Fei 2021
($800 rb) flash loan lintas fungsi menggerakkan harga+posisi.
Korpus: oracle/integrasi eksternal 90 teknik, manipulasi harga/flash
loan 101 — komposisi lintas protokol bentuk terbayar besar.
Jalur detail: konsumen harga (answer>0, updatedAt vs heartbeat,
`decimals()` dibaca, `latestAnswer()` tanpa timestamp berbahaya);
oracle freeze & likuidasi diri melewati spread; fee likuidasi >
potongan (11 laporan) dan pengulangan akun underfunded; spot/flash
lintas fungsi; pertahanan Chainlink termasuk L2 sequencer uptime +
grace period, bounds, pause bukan harga terakhir.

### 4. Siklus hidup & logika state protokol
Transisi melompati syarat; klaim ganda; settlement parsial; batas
waktu/fase tak konsisten antar-fungsi. **Severity** Sedang–Kritis;
naik bila keuntungan tak sah/kerugian lintas posisi, turun bila efek
terbatas reversibel. **Bukti:** diagram transisi, state awal/akhir,
aturan spec target yang dilanggar, penerima dan besaran dampak.
**Alur:** gambar mesin state (state, transisi sah, pemicu, syarat);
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

### 5. Interaksi eksternal, reentrancy & CPI trust
Callback sebelum state konsisten; read-only reentrancy; target CPI
tak terikat program sah; signer diteruskan terlalu luas.
**Severity** Sedang–Kritis; naik bila saldo/custody berubah tanpa hak;
callback tanpa efek keamanan bukan temuan. **Bukti:** graf panggilan,
batas kepercayaan, titik state tak konsisten, delta akhir di fork.
**Alur:** tandai panggilan eksternal (transfer, callback token, CPI,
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
W3-110–W3-112). Pertahanan: CEI, guard termasuk jalur baca sensitif,
SWC-104 nilai balik low-level call diperiksa.

### 6. Signature, nonce & replay
Domain/chain binding hilang; nonce tak dikonsumsi benar; expiry
diabaikan; parameter penting tak ditandatangani. **Severity**
Sedang–Kritis; naik bila otorisasi aset berlaku ulang/di konteks
lain, turun bila aksi replay memang idempoten. **Bukti:** field
terikat vs tidak, konteks validasi, efek tak terotorisasi terbukti.
**Alur:** daftar field masuk hash (chain id, kontrak, nonce, expiry,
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

### 7. Upgrade, inisialisasi & governance
Initializer tak dilindungi; storage layout bentrok; quorum/timelock
tak konsisten; migrasi merusak state. **Severity** Sedang–Kritis;
naik bila pengambilalihan di luar model admin terdokumentasi atau
rugi saat upgrade; kuasa admin terdokumentasi bukan bug sendiri.
**Bukti:** versi/deployment, konfigurasi on-chain, model kepercayaan
docs target, perubahan otoritas/state terbukti. **Alur:** baca model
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
pulih. **Bukti:** domain asal/tujuan, aturan verifikasi/finalitas,
state kedua sisi, aset dan batas dampak; modul Bridge skill utama
punya checklist sendiri. **Alur:** petakan pesan ujung-ke-ujung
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

### 9. Asumsi token & adaptor
Fee-on-transfer tak dihitung; rebasing; return value tak ditangani;
hook/ekstensi ERC-777/Token-2022 tak diperhitungkan. **Severity**
Rendah–Kritis; naik hanya token benar-benar didukung dan rugi
sistemik, turun token hipotetis di luar scope/dukungan. **Bukti:**
token didukung, semantiknya, dicatat vs diterima, delta pengguna/
protokol. **Alur:** daftar token didukung dari deployment/docs bukan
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
withdraw/unstake tak tersedia. **Severity** Rendah–Kritis; naik
freeze permanen/material tanpa pemulihan, turun gangguan singkat
berjalur alternatif. **Bukti:** operasi berhenti, terdampak,
durasi/batas, pemulihan tersedia atau terbukti absen, dana terkunci
dari saldo nyata bukan TVL mentah. **Alur:** daftar operasi wajib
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

## Varian pendalaman (oracle fork, lab W3-277–W3-285)

- **Partial-fill residual (1/9):** wrapper menarik penuh, router isi
  sebagian, sisa tak direfund dan allowance tak direset — residu
  terperangkap permanen (preseden Immunefi Attackathon Plume).
  Oracle: residu = masuk − terpakai − refund, mock router 1 wei.
- **Read-only reentrancy (5/3):** view state tak konsisten di tengah
  callback; integrator meminjamkan berlebih (Sentiment/Balancer);
  guard biasa tak menutup jalur baca.
- **Matriks weird-ERC20 (9):** fee, rebasing, callback ERC-777,
  return false/kosong, blacklist-revert, approve non-nol, desimal
  ganjil — satu mock per perilaku; vonis kredit vs delta aktual.
- **Reserve desync (3/5):** hook/direct-transfer memutasi saldo pair,
  sync/skim/gulp tanpa izin menghargai ulang pool.
- **Solana PDA & revival (2/4):** seed menghilangkan mint/otoritas
  dipercaya, `init_if_needed` substitution, akun tertutup hidup lagi
  dengan klaim lama.
- **ERC-4337/EIP-7702 (2/6):** scope session-key melebar, UserOp
  replay/kedaluwarsa, griefing paymaster postOp, delegasi tak
  terduga — akun pintar sendiri.
- **Implementation belum terinisialisasi (7/10):** proxy
  terinisialisasi, implementation tidak (Wormhole); berhenti di
  bukti inisialisasi fork.
- **Retry mengubah belanja (6/1):** rebuild intent mengubah
  penerima/nilai di bawah persetujuan sama.

Ronde 2 (W3-300–W3-303): pembulatan Σ bagian vs total (floor agregat
vs ceiling per-user tanpa rekonsiliasi = shaving, ukur wei/iterasi);
SIWE nonce/domain/chain + replay lintas akun; indexer rollback reorg
+ kredit ganda; exit saat dependensi pause. Ronde 7 (W3-436–W3-439):
sticky-latch pool solvent, exit witness/dust closure, frozen-mark
settlement, unit conservation.

## Detail Files

Buka dengan `muse.read` berkas kelas yang disentuh target:
- `references/akuntansi-akses.md` — kelas 1–2: vault/share/reward,
  otoritas/akun Solana.
- `references/oracle-state.md` — kelas 3–4: harga/likuidasi, mesin
  state/klaim.
- `references/interaksi-signature.md` — kelas 5–6 incl.
  calldata/multicall W3-110–W3-112: callback/hook/CPI, signature.
- `references/upgrade-bridge.md` — kelas 7–8: upgradeable/
  governance, pesan lintas domain.
- `references/token-liveness.md` — kelas 9–10: token tak standar,
  operasi bisa macet.

## Pola ECC (affaan-m/ECC, MIT — ditulis ulang)
Desimal token dibaca runtime per chain+token, cache sadar chain,
token bridged diuji drift desimalnya, normalisasi pembulatan
eksplisit. AMM/vault: akuntansi internal, ukur token yang
benar-benar diterima, share math tidak bergantung balanceOf mentah
sehingga donasi tidak menggeser harga share; swap wajib slippage
dan deadline, oracle TWAP, admin dua langkah. Lab W3-478..W3-479.

## Pendalaman 28 Des 2026 — share inflation, domain, witness (lab W3-536–W3-538)

- **W3-536 Share inflation first-depositor:** vault ERC-4626 fork, deposit 1 wei, donasi langsung, korban canary deposit; terbukti bila share korban terdilusi dan penyerang menarik > modal+donasi. Kontrol: virtual shares/minimum mint.
- **W3-537 EIP-712 chainId 0/absen:** signature canary diputar di fork chain lain; terbukti bila diterima dua chain. Kontrol: domain `chainId=block.chainid` menolak.
- **W3-538 Permit2 witness tak terikat:** witness diubah, signature integrator dipertahankan; terbukti bila transfer lolos. Kontrol: witness hash masuk digest, perubahan ditolak.

## Pendalaman ronde 2b 28 Des 2026 — epoch, 0-RTT, MCP roots

- **Bridge validator-epoch skew:** Aset/input: adapter bridge di fork, paket pesan canary bertanda tangan set validator epoch lama sesudah rotasi epoch aktif. Kontrol negatif: paket epoch aktif yang sama diterima, paket epoch lama tanpa tanda tangan valid ditolak. Vonis: TERBUKTI bila paket epoch lama tetap dieksekusi/mint sesudah rotasi; tidak terbukti bila hanya diterima sebelum rotasi atau ditolak epoch-check. Batas izin: fork/testnet, kunci validator canary sendiri, tanpa mainnet.
- **ERC-4337 validation-vs-execution divergence:** Aset/input: EntryPoint+account/paymaster canary di fork, UserOp yang fase validasinya menyentuh storage terlarang/berubah sehingga hasil simulasi bundler beda dari eksekusi handleOps. Kontrol negatif: UserOp sama dengan validasi read-only statis, simulasi=eksekusi. Vonis: TERBUKTI bila state keamanan (nonce/deposit/allowance) pasca-eksekusi beda dari simulasi dan bisa diulang; revert jinak saja bukan temuan. Batas izin: fork/testnet akun sendiri.

## Metode per tool 28 Des 2026 — scarb dimaksimalkan (lab W3-542–W3-544)

- **W3-542 Manifest/dependency drift:** versi dependensi Cairo tak terkunci vs
  lockfile; vonis bila build menarik versi beda dari yang diaudit. Kontrol:
  proyek terkunci menarik versi sama.
- **W3-543 Workspace package tak terdaftar:** paket di workspace tak ada di
  manifest utama; vonis bila kode paket ikut ter-build. Kontrol: paket terdaftar.
- **W3-544 Profile build beda:** dev vs release, assert/overflow check hilang di
  release; vonis bila perilaku batas beda antarprofile di test lokal. Kontrol:
  profile sama perilaku sama. Semua lokal/fork, tanpa mainnet.

## Metode per tool lanjutan 28 Des 2026 — anvil, snforge, medusa, stellar (lab W3-545–W3-556)

- **anvil W3-545–W3-547:** fork impersonasi peran, time-warp/snapshot,
  urutan transaksi satu block. Kontrol: peran jujur ditolak, urutan
  normal tidak menyimpang.
- **snforge W3-548–W3-550:** felt252 wrap, fork cheat caller/timestamp,
  hostile mock. Kontrol: nilai dalam batas normal, mock jujur sama.
- **medusa W3-551–W3-553:** fuzz multi-aktor, corpus bersama,
  dual-objective. Kontrol: invarian jujur bertahan, aktor tunggal diam.
- **stellar W3-554–W3-556:** trustline/clawback, authorization tree,
  TTL/resource sequence. Kontrol: akun canary normal, auth lengkap lolos.
- Fork/testnet canary saja, tidak mainnet; hasil tool = lead sampai
  bukti oracle + kontrol negatif bersih.

## Kandidat ide Certora (karantina — bukan metode lab)

Status: **kandidat pola, dikarantina**. Pembekuan metode berlaku:
daftar ini TIDAK menambah jumlah metode lab, tidak diberi ID lab,
dan tidak jadi jalur utama. Yang sudah terpakai baru satu metode
Certora (W3-534 parametric, 4 rule CVL di Paxos: conservation,
transferFrom_exact, free_never_exceeds_balance, satisfy
anti-vacuity). Ide di bawah baru boleh dipromosikan menjadi metode
bila: (1) dipakai pada hunt sungguhan dengan artefak nyata
(counterexample/trace Prover + kontrol negatif/satisfy pasangan),
(2) tercatat di buku hasil, dan (3) menggantikan metode yang
terpangkas — bukan menambah plafon. Anggaran Certora tetap:
gratis saja, maks 1.900 menit/bulan lalu lewati metode Certora,
pakai hemat, hormati 3.000 request/jam; ingatkan operator di
1.900 menit/bulan. Hasil Prover mentah = lead, bukan temuan;
counterexample wajib direproduksi (fork/PoC) sebelum vonis.

1. **Kontrol akses parametrik** — hanya peran berwenang mengubah
   state sensitif (owner/admin/pauser) untuk semua method.
   Input: daftar method + peran. Kontrol: satisfy pemanggilan sah
   berhasil. Artefak: counterexample alamat tak berwenang.
2. **Solvensi/backing invariant** — total klaim (shares × harga)
   tidak pernah melebihi aset kontrak. Input: saldo/totalSupply.
   Kontrol: satisfy deposit–redeem normal. Artefak: trace klaim >
   aset.
3. **Monotonisitas harga share** — share price tidak turun oleh
   aksi pengguna biasa (anti share-inflation/donasi). Input:
   convertToAssets/Shares. Artefak: urutan deposit-donasi-redeem
   yang menurunkan harga.
4. **Arah pembulatan** — pembulatan selalu menguntungkan protokol,
   bukan pengguna (deposit/redeem/mint/burn). Input: fungsi
   konversi. Kontrol: kasus pas tanpa sisa. Artefak: nilai yang
   membulatkan ke arah pengguna.
5. **Mesin keadaan** — transisi status hanya lewat jalur sah
   (belum mulai → aktif → selesai; tidak mundur/lompat). Input:
   enum status + method. Artefak: transisi ilegal yang lolos.
6. **Pause benar-benar menghentikan** — saat paused, semua method
   nilai (transfer/deposit/withdraw) revert kecuali yang
   diizinkan. Artefak: method yang tetap jalan saat pause.
7. **Allowance tepat** — transferFrom mengurangi allowance tepat
   sebesar amount, kecuali infinite approval. Artefak: selisih
   allowance.
8. **Batas oracle** — harga yang dipakai tidak menyimpang dari
   sumber melebihi ambang; data basi (stale) ditolak. Input:
   feed + heartbeat. Artefak: harga basi yang diterima.
9. **Likuidasi hanya saat tidak sehat** — posisi sehat tidak bisa
   dilikuidasi; bonus likuidasi tidak melebihi batas. Artefak:
   likuidasi posisi sehat.
10. **Ghost variable + hooks akuntansi** — jumlah semua saldo
    individu (ghost sum) selalu sama dengan
    totalSupply/totalAssets, termasuk jalur mint/burn/fee; versi
    kuat conservation yang menutup celah artefak model spec.
11. **Upgrade/storage layout** — slot variabel penting tidak
    berubah makna sesudah upgrade (proxy). Input: layout
    lama–baru. Artefak: slot yang bergeser.
12. **Sanity + mutasi spec** — tiap rule wajib punya satisfy
    pasangan dan diuji terhadap mutan kode (sengaja dirusak satu
    baris) untuk membuktikan rule menangkap bug, bukan vacuous.
    Artefak: mutan yang lolos = rule lemah.
