---
name: app-audit
description: >-
  Audit aplikasi mobile/desktop/Electron: IPC, penyimpanan, updater, WebView, wallet native. Muat saat target aplikasi.
---

# Audit Aplikasi — inventaris paket, lalu batas kepercayaan

Pakai aplikasi dan akun uji milik sendiri, di device atau emulator sendiri.
Aturan main ada di `../../RULES.md`. File ini isinya alur dan perintah
kode saja; penjelasan panjangnya di `references/`.

## 0. Berhenti di sini kalau ini terjadi

- Tidak ada device/emulator + akun uji → permukaan runtime 0%.
- Biner bukan rilis shipping → cek versi dulu (Gate 10).
- Temuan hanya di build debug → bukan temuan rilis.

## 1. Alur kita (ikut urutan ini)

0. **Triase+scope**— listing, versi shipping, kelas fokus (hunt-methodology tahap 0–1).
1. **Scope aplikasi**— aplikasi + versi shipping yang in-scope.
2. **Inventaris lokal**— manifest, permission, exported, dependensi.
3. **Batas kepercayaan**— IPC, WebView, updater, penyimpanan, wallet native (references/).
4. **Canary**— akun/data uji sendiri di device/emulator.
5. **Uji berpasangan**+ artefak (log/screenshot teredaksi).
6. **Cek gerbang lalu tulis.**

## 2. Kalau ketemu ini, kerjakan itu

| Sinyal | Langkah |
|---|---|
| IPC / penyimpanan | references/ipc-penyimpanan.md |
| Updater / WebView | references/updater-webview.md |
| Wallet native | references/wallet-native.md |

| Butuh paket uji siap pakai | references/metode-uji.md — paket APP-IPC/STOR/WALLET/NATIVE/UPD/WEB |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/app_inventory.py ./app-src
python3 scripts/app_inventory.py ./app-src --json > evidence/inventory.json
python3 scripts/app_inventory.py --self-test
python3 ../hunt-methodology/scripts/tool_prompt.py prompt app-audit APP-IPC-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Terbukti = penyimpangan di rilis shipping dengan data canary + kontrol bersih.

## 5. Detail

- `references/ipc-penyimpanan.md`
- `references/metode-uji.md`
- `references/permukaan.md`
- `references/updater-webview.md`
- `references/wallet-native.md`
