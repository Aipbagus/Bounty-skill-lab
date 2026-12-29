---
name: web3-audit
description: >-
  Audit smart contract/program: akuntansi, akses, oracle, signature, upgrade, bridge, token. Muat saat target web3.
---

# Audit Web3 — kontrak dulu, lead kemudian, fork membuktikan

**Pengujian berizin saja**: scope program resmi, canary sendiri, lab lokal.
Aturan main: `../../RULES.md`. Detail panjang ada di `references/` — file
ini hanya alur + kode yang dijalankan, supaya tidak memutar.

## 0. Cek bunuh cepat (sebelum gali)

- Source tidak cocok dengan deployed (alamat/bytecode) → berhenti, itu bukan target.
- Versi deprecated / sudah diperbaiki di rilis shipping → mati, jangan paketkan.
- Tidak ada fork/canary → lead saja, jangan vonis.

## 1. Alur (tahap alur gabungan hunt-methodology, jangan dibalik)

0. **Triase+scope** — listing, known-issues, kelas fokus (hunt-methodology tahap 0–1).
1. **Scope kontrak** — kontrak + impacts in-scope dari listing resmi.
2. **Peta permukaan** — fungsi external/public, peran, aset yang bergerak.
3. **Pindai lokal** — `web3_scan.py` menghasilkan lead berbaris, bukan temuan.
4. **Pilih invariant** — akuntansi, akses, oracle, signature, upgrade, bridge (references/).
5. **Buktikan di fork** — PoC lokal terukur + kontrol negatif pasangan.
6. **Cek gerbang** — tracker, deprecation, rilis shipping, duplikat.
7. **Tulis** — fund-loss direct/indirect/none sesuai yang PoC buktikan.

## 2. Routing — sinyal → langkah

| Sinyal | Langkah |
|---|---|
| Saldo/share tidak klop | references/akuntansi-akses.md |
| Harga basi / likuidasi | references/oracle-state.md |
| Replay / tanda tangan | references/interaksi-signature.md |
| Proxy / bridge | references/upgrade-bridge.md |
| Token aneh / liveness | references/token-liveness.md |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/web3_scan.py ./contracts
python3 scripts/web3_scan.py ./contracts --json > evidence/leads.json
python3 scripts/web3_scan.py --self-test
# lanjut: forge test --fork-url <rpc> --match-test <poc>   # fork lokal, bukan mainnet
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Lead dari pindai ≠ bug. Terbukti hanya sesudah PoC fork menunjukkan penyimpangan + dampak, kontrol negatif bersih.

## 5. Detail

- `references/akuntansi-akses.md`
- `references/interaksi-signature.md`
- `references/lengkap.md`
- `references/oracle-state.md`
- `references/token-liveness.md`
- `references/upgrade-bridge.md`
