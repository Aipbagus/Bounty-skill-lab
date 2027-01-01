---
name: web3-audit
description: >-
  Audit smart contract/program: akuntansi, akses, oracle, signature, upgrade, bridge, token. Muat saat target web3.
---

# Audit Web3 — kontrak dulu, lead kemudian, fork membuktikan

Hanya kontrak yang masuk scope. Pembuktian di fork lokal, bukan mainnet.
Aturan main ada di `../../RULES.md`. File ini isinya alur dan perintah
kode saja; penjelasan panjangnya di `references/`.

## 0. Berhenti di sini kalau ini terjadi

- Source tidak cocok dengan deployed (alamat/bytecode) → berhenti, itu bukan target.
- Versi deprecated / sudah diperbaiki di rilis shipping → mati, jangan paketkan.
- Tidak ada fork/canary → lead saja, jangan vonis.

## 1. Alur kita (ikut urutan ini)

0. **Triase+scope**— listing, known-issues, kelas fokus (hunt-methodology tahap 0–1).
1. **Scope kontrak**— kontrak + impacts in-scope dari listing resmi.
2. **Peta permukaan**— fungsi external/public, peran, aset yang bergerak.
3. **Pindai lokal**— `web3_scan.py` menghasilkan lead berbaris, bukan temuan.
4. **Pilih invariant**— akuntansi, akses, oracle, signature, upgrade, bridge (references/).
5. **Buktikan di fork**— PoC lokal terukur + kontrol negatif pasangan.
6. **Cek gerbang**— tracker, deprecation, rilis shipping, duplikat.
7. **Tulis**— fund-loss direct/indirect/none sesuai yang PoC buktikan.

## 2. Kalau ketemu ini, kerjakan itu

| Sinyal | Langkah |
|---|---|
| Saldo/share tidak klop | references/akuntansi-akses.md |
| Harga basi / likuidasi | references/oracle-state.md |
| Replay / tanda tangan | references/interaksi-signature.md |
| Proxy / bridge | references/upgrade-bridge.md |
| Token aneh / liveness | references/token-liveness.md |

| Butuh paket uji fork siap pakai | references/metode-uji.md — paket W3-ACC/ACCESS/ORACLE/STATE/CALL/SIGN/UPGRADE/BRIDGE/TOKEN/LIVE |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/web3_scan.py ./contracts
python3 scripts/web3_scan.py ./contracts --json > evidence/leads.json
python3 scripts/web3_scan.py --self-test
# Lanjut: forge test --fork-url <rpc> --match-test <poc>   # fork lokal, bukan mainnet
python3 ../hunt-methodology/scripts/tool_prompt.py prompt web3-audit W3-ACC-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Lead dari pindai ≠ bug. Terbukti hanya sesudah PoC fork menunjukkan penyimpangan + dampak, kontrol negatif bersih.

## 5. Detail

- `references/akuntansi-akses.md`
- `references/interaksi-signature.md`
- `references/metode-uji.md`
- `references/oracle-state.md`
- `references/permukaan.md`
- `references/token-liveness.md`
- `references/upgrade-bridge.md`
