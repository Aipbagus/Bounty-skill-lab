# Metode Uji — web3-audit

## Varian uji

- **Partial-fill residual (1/9):**wrapper menarik penuh, router isi
  sebagian, sisa tak direfund dan allowance tak direset — residu
  terperangkap permanen (preseden Immunefi Attackathon Plume).
  Oracle: residu = masuk − terpakai − refund, mock router 1 wei.
- **Read-only reentrancy (5/3):**view state tak konsisten di tengah
  callback; integrator meminjamkan berlebih (Sentiment/Balancer);
  guard biasa tak menutup jalur baca.
- **Matriks weird-ERC20 (9):**fee, rebasing, callback ERC-777,
  return false/kosong, blacklist-revert, approve non-nol, desimal
  ganjil — satu mock per perilaku; vonis kredit vs delta aktual.
- **Reserve desync (3/5):**hook/direct-transfer memutasi saldo pair,
  sync/skim/gulp tanpa izin menghargai ulang pool.
- **Solana PDA & revival (2/4):**seed menghilangkan mint/otoritas
  dipercaya, `init_if_needed` substitution, akun tertutup hidup lagi
  dengan klaim lama.
- **ERC-4337/EIP-7702 (2/6):**scope session-key melebar, UserOp
  replay/kedaluwarsa, griefing paymaster postOp, delegasi tak
  terduga — akun pintar sendiri.
- **Implementation belum terinisialisasi (7/10):**proxy
  terinisialisasi, implementation tidak (Wormhole); berhenti di
  bukti inisialisasi fork.
- **Retry mengubah belanja (6/1):**rebuild intent mengubah
  penerima/nilai di bawah persetujuan sama.

Ronde 2 : pembulatan Σ bagian vs total (floor agregat
vs ceiling per-user tanpa rekonsiliasi = shaving, ukur wei/iterasi);
SIWE nonce/domain/chain + replay lintas akun; indexer rollback reorg
+ kredit ganda; exit saat dependensi pause. Ronde 7 :
sticky-latch pool solvent, exit witness/dust closure, frozen-mark
settlement, unit conservation.


## Desimal token dan akuntansi AMM
Desimal token dibaca runtime per chain+token, cache sadar chain,
token bridged diuji drift desimalnya, normalisasi pembulatan
eksplisit. AMM/vault: akuntansi internal, ukur token yang
benar-benar diterima, share math tidak bergantung balanceOf mentah
sehingga donasi tidak menggeser harga share; swap wajib slippage
dan deadline, oracle TWAP, admin dua langkah. Lab ...


## Share inflation, domain, witness

- **Share inflation first-depositor:**vault ERC-4626 fork, deposit 1 wei, donasi langsung, korban canary deposit; terbukti bila share korban terdilusi dan penyerang menarik > modal+donasi. Kontrol: virtual shares/minimum mint.
- **EIP-712 chainId 0/absen:**signature canary diputar di fork chain lain; terbukti bila diterima dua chain. Kontrol: domain `chainId=block.chainid` menolak.
- **Permit2 witness tak terikat:**witness diubah, signature integrator dipertahankan; terbukti bila transfer lolos. Kontrol: witness hash masuk digest, perubahan ditolak.


## Metode tambahan

- **Bridge validator-epoch skew:**Aset/input: adapter bridge di fork, paket pesan canary bertanda tangan set validator epoch lama sesudah rotasi epoch aktif. Kontrol negatif: paket epoch aktif yang sama diterima, paket epoch lama tanpa tanda tangan valid ditolak. Vonis: TERBUKTI bila paket epoch lama tetap dieksekusi/mint sesudah rotasi; tidak terbukti bila hanya diterima sebelum rotasi atau ditolak epoch-check. Batas izin: fork/testnet, kunci validator canary sendiri, tanpa mainnet.
- **ERC-4337 validation-vs-execution divergence:**Aset/input: EntryPoint+account/paymaster canary di fork, UserOp yang fase validasinya menyentuh storage terlarang/berubah sehingga hasil simulasi bundler beda dari eksekusi handleOps. Kontrol negatif: UserOp sama dengan validasi read-only statis, simulasi=eksekusi. Vonis: TERBUKTI bila state keamanan (nonce/deposit/allowance) pasca-eksekusi beda dari simulasi dan bisa diulang; revert jinak saja bukan temuan. Batas izin: fork/testnet akun sendiri.


## Metode tool — scarb

- **Manifest/dependency drift:**versi dependensi Cairo tak terkunci vs
  lockfile; vonis bila build menarik versi beda dari yang diaudit. Kontrol:
  proyek terkunci menarik versi sama.
- **Workspace package tak terdaftar:**paket di workspace tak ada di
  manifest utama; vonis bila kode paket ikut ter-build. Kontrol: paket terdaftar.
- **Profile build beda:**dev vs release, assert/overflow check hilang di
  release; vonis bila perilaku batas beda antarprofile di test lokal. Kontrol:
  profile sama perilaku sama. Semua lokal/fork, tanpa mainnet.


## Metode tool — anvil, snforge, medusa, stellar

- **anvil **fork impersonasi peran, time-warp/snapshot,
  urutan transaksi satu block. Kontrol: peran jujur ditolak, urutan
  normal tidak menyimpang.
- **snforge **felt252 wrap, fork cheat caller/timestamp,
  hostile mock. Kontrol: nilai dalam batas normal, mock jujur sama.
- **medusa **fuzz multi-aktor, corpus bersama,
  dual-objective. Kontrol: invarian jujur bertahan, aktor tunggal diam.
- **stellar **trustline/clawback, authorization tree,
  TTL/resource sequence. Kontrol: akun canary normal, auth lengkap lolos.
- Fork/testnet canary saja, tidak mainnet; hasil tool = lead sampai
  bukti oracle + kontrol negatif bersih.


## Metode Certora

Status: **metode tambahan**. Pembekuan metode berlaku:
daftar ini TIDAK menambah jumlah metode lab, tidak diberi ID lab,
dan tidak jadi jalur utama. Yang sudah terpakai baru satu metode
Certora (parametric, 4 rule CVL di Paxos: conservation,
transferFrom_exact, free_never_exceeds_balance, satisfy
anti-vacuity). Ide di bawah baru boleh dipromosikan menjadi metode
bila: (1) dipakai pada hunt sungguhan dengan artefak nyata
(counterexample/trace Prover + kontrol negatif/satisfy pasangan),
(2) tercatat di catatan hasil, dan (3) menggantikan metode yang
terpangkas — bukan menambah plafon. Anggaran Certora tetap:
gratis saja, maks 1.900 menit/bulan lalu lewati metode Certora,
pakai hemat, hormati 3.000 request/jam; ingatkan operator di
1.900 menit/bulan. Hasil Prover mentah = lead, bukan temuan;
counterexample wajib direproduksi (fork/PoC) sebelum vonis.

1. **Kontrol akses parametrik**— hanya peran berwenang mengubah
   state sensitif (owner/admin/pauser) untuk semua method.
   Input: daftar method + peran. Kontrol: satisfy pemanggilan sah
   berhasil. Artefak: counterexample alamat tak berwenang.
2. **Solvensi/backing invariant**— total klaim (shares × harga)
   tidak pernah melebihi aset kontrak. Input: saldo/totalSupply.
   Kontrol: satisfy deposit–redeem normal. Artefak: trace klaim >
   aset.
3. **Monotonisitas harga share**— share price tidak turun oleh
   aksi pengguna biasa (anti share-inflation/donasi). Input:
   convertToAssets/Shares. Artefak: urutan deposit-donasi-redeem
   yang menurunkan harga.
4. **Arah pembulatan**— pembulatan selalu menguntungkan protokol,
   bukan pengguna (deposit/redeem/mint/burn). Input: fungsi
   konversi. Kontrol: kasus pas tanpa sisa. Artefak: nilai yang
   membulatkan ke arah pengguna.
5. **Mesin keadaan**— transisi status hanya lewat jalur sah
   (belum mulai → aktif → selesai; tidak mundur/lompat). Input:
   enum status + method. Artefak: transisi ilegal yang lolos.
6. **Pause benar-benar menghentikan**— saat paused, semua method
   nilai (transfer/deposit/withdraw) revert kecuali yang
   diizinkan. Artefak: method yang tetap jalan saat pause.
7. **Allowance tepat**— transferFrom mengurangi allowance tepat
   sebesar amount, kecuali infinite approval. Artefak: selisih
   allowance.
8. **Batas oracle**— harga yang dipakai tidak menyimpang dari
   sumber melebihi ambang; data basi (stale) ditolak. Input:
   feed + heartbeat. Artefak: harga basi yang diterima.
9. **Likuidasi hanya saat tidak sehat**— posisi sehat tidak bisa
   dilikuidasi; bonus likuidasi tidak melebihi batas. Artefak:
   likuidasi posisi sehat.
10. **Ghost variable + hooks akuntansi**— jumlah semua saldo
    individu (ghost sum) selalu sama dengan
    totalSupply/totalAssets, termasuk jalur mint/burn/fee; versi
    kuat conservation yang menutup celah artefak model spec.
11. **Upgrade/storage layout**— slot variabel penting tidak
    berubah makna sesudah upgrade (proxy). Input: layout
    lama–baru. Artefak: slot yang bergeser.
12. **Sanity + mutasi spec**— tiap rule wajib punya satisfy
    pasangan dan diuji terhadap mutan kode (sengaja dirusak satu
    baris) untuk membuktikan rule menangkap bug, bukan vacuous.
    Artefak: mutan yang lolos = rule lemah.


## Templat uji siap pakai

Semua templat ini jalan di fork/testnet dengan akun canary sendiri,
bukan mainnet. Polanya sama: keadaan awal dicatat, satu variabel
diubah, kontrol pasangan dijalankan, angka sebelum/sesudah ditulis.
Nama fungsi diganti dengan fungsi target yang masuk scope.

Kontrol akses — pemanggil tanpa peran harus ditolak:

```solidity
function test_AksesTanpaPeran() public {
    vm.prank(canaryTanpaPeran);
    vm.expectRevert();
    target.fungsiAdmin(); // ganti: mint/pause/setOracle/upgrade
}
```

Replay tanda tangan — payload sah yang sama tidak boleh jalan dua kali:

```solidity
function test_Replay() public {
    target.eksekusi(payload, tandaTangan);      // kontrol: berhasil
    vm.expectRevert();
    target.eksekusi(payload, tandaTangan);      // uji: byte persis sama
}
```

Varian: pengaju diganti akun canary lain; chainId fork diganti;
satu parameter penerima/jumlah diubah tanpa tanda tangan ulang.
Sinyal: salah satu varian tetap dieksekusi.

Pembulatan — deposit lalu tarik kembali, kerugian tidak boleh
berpindah ke protokol:

```solidity
uint256[5] memory jumlah = [uint256(1), 2, 3, 10, 100];
for (uint256 i = 0; i < jumlah.length; i++) {
    uint256 sebelum = token.balanceOf(canary);
    uint256 share = vault.deposit(jumlah[i], canary);
    vault.redeem(share, canary, canary);
    assertLe(token.balanceOf(canary), sebelum);
}
```

Share inflation — urutan angkanya yang jadi bukti:

```text
1. canary A deposit 1 wei            -> catat share A
2. A transfer langsung 10 ether      -> donasi ke vault
3. canary B deposit 1 ether          -> catat share B
4. B redeem semua                    -> catat token kembali
Terbukti bila B kembali < modalnya dan A menarik > modal + donasi.
Kontrol: vault dengan virtual shares/minimum mint, urutan sama.
```

Oracle basi — majukan waktu melewati heartbeat, harga lama tidak
boleh tetap dipakai:

```solidity
vm.warp(block.timestamp + heartbeat + 1);
vm.expectRevert();
target.ambilHarga(); // atau fungsi yang memakai harga itu
```

Pause — saat berhenti, fungsi nilai harus ikut berhenti:

```solidity
target.pause(); // oleh peran sah di fork
vm.expectRevert();
target.withdraw(jumlahCanary);
```

Allowance — `transferFrom` mengurangi izin tepat sebesar jumlah,
kecuali izin tak terbatas yang memang disengaja:

```solidity
token.approve(spenderCanary, 100);
vm.prank(spenderCanary);
token.transferFrom(canary, penerimaCanary, 30);
assertEq(token.allowance(canary, spenderCanary), 70);
```

Reentrancy — penerima canary mencoba masuk lagi sekali, saldo akhir
tidak boleh melebihi haknya:

```solidity
contract PenerimaCanary {
    bool masukLagi;
    receive() external payable {
        if (!masukLagi) { masukLagi = true; target.withdraw(); }
    }
}
```

Kontrolnya: penerima biasa tanpa callback. Sinyal: total yang
diterima penerima canary > saldo yang tercatat untuknya.

Catatan tiap uji: blok fork, alamat canary, angka sebelum/sesudah,
hasil kontrol, lalu vonis. Angka tanpa kontrol pasangan = lead.
