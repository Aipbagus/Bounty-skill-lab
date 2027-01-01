# Arena Web3

Metode uji kontrak hidup di Uji dalam `../../hunt-methodology/SKILL.md` paket ini; berkas ini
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

1. **Kontrak/program inti**— EVM (Solidity), Solana (Rust/Anchor):
   vault, lending, AMM, staking, token.
2. **Komposisi & dependensi ekonomi**— oracle, pricing, likuidasi,
   asumsi token, integrasi antarprotokol.
3. **Governance, admin & upgrade**— inisialisasi, peran, timelock,
   migrasi, storage layout, jalur darurat.
4. **Bridge & messaging lintas domain**— asal pesan, finalitas,
   replay, pemetaan aset.
5. **Off-chain protokol**— relayer, keeper, indexer, signer, backend
   dApp: otorisasi API/signing dinilai kacamata Web/API; wallet klien
   di arena aplikasi.

Metode: deviasi-spesifikasi — bekukan pin → baca spec/ADR/invarian
target → tulis invarian → periksa SETIAP situs tulis per invarian →
telusuri aliran nilai ke batas terukur. Wiki sama: *"Start with the
invariant… list every function that can change one side. The bug is
almost always a path that changes the real balance or the stored
value without the matching update."* Modul Uji Adversarial dan
gerbang Validasi (Gate 8/8X/9/10) tetap berlaku penuh.

**Tool dasar:**Foundry (`forge test` fork lokal, `cast` state),
Slither (lead, bukan bukti), Echidna/Medusa (fuzz invarian stateful
multi-aktor, gerbang harness Validasi). PoC selalu fork lokal, tak
pernah mainnet/testnet publik.

Kelas 1, 2, 4 rumah deviasi-spesifikasi: kandidat kuat lahir dari
invarian dilanggar, bukan pola permukaan. Sebelum memaketkan: Gate 8
tracker repo target, 8X prior-art ekosistem, 9 deprecation versi
persis ini; spam closure BOB/Beefy lahir dari gerbang terlambat. Dana
terdampak dari saldo/posisi yang benar-benar terekspos, berlapis
(terkunci pada saldo hari ini vs total vault), cek kesegaran
aktivitas — vault besar mati ≠ vault hidup.
