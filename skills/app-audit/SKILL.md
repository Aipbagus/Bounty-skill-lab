---
name: app-audit
description: >-
  Audit aplikasi mobile/desktop/Electron: IPC, penyimpanan, updater, WebView, wallet native. Muat saat target aplikasi.
---

# Audit Aplikasi — inventaris paket, lalu batas kepercayaan

**Pengujian berizin saja**: scope program resmi, canary sendiri, lab lokal.
Aturan main: `../../RULES.md`. Detail panjang ada di `references/` — file
ini hanya alur + kode yang dijalankan, supaya tidak memutar.

## 0. Cek bunuh cepat (sebelum gali)

- Tidak ada device/emulator + akun uji → permukaan runtime 0%.
- Biner bukan rilis shipping → cek versi dulu (Gate 10).
- Temuan hanya di build debug → bukan temuan rilis.

## 1. Alur (tahap alur gabungan hunt-methodology, jangan dibalik)

0. **Triase+scope** — listing, versi shipping, kelas fokus (hunt-methodology tahap 0–1).
1. **Scope aplikasi** — aplikasi + versi shipping yang in-scope.
2. **Inventaris lokal** — manifest, permission, exported, dependensi.
3. **Batas kepercayaan** — IPC, WebView, updater, penyimpanan, wallet native (references/).
4. **Canary** — akun/data uji sendiri di device/emulator.
5. **Uji berpasangan** + artefak (log/screenshot teredaksi).
6. **Cek gerbang lalu tulis.**

## 2. Routing — sinyal → langkah

| Sinyal | Langkah |
|---|---|
| IPC / penyimpanan | references/ipc-penyimpanan.md |
| Updater / WebView | references/updater-webview.md |
| Wallet native | references/wallet-native.md |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/app_inventory.py ./app-src
python3 scripts/app_inventory.py ./app-src --json > evidence/inventory.json
python3 scripts/app_inventory.py --self-test
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Terbukti = penyimpangan di rilis shipping dengan data canary + kontrol bersih.

## 5. Detail

- `references/ipc-penyimpanan.md`
- `references/lengkap.md`
- `references/updater-webview.md`
- `references/wallet-native.md`
