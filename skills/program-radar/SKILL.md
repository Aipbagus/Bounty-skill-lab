---
name: program-radar
description: >-
  Radar program: delta segar, discovery, saring kelayakan/fee/crowd. Muat saat memilih/memantau program.
---

# Radar Program — saring dulu, gali yang layak

Radar ini untuk memilih program, bukan untuk langsung menggali.
Aturan main ada di `../../RULES.md`. File ini isinya alur dan perintah
kode saja; penjelasan panjangnya di `references/`.

## 0. Berhenti di sini kalau ini terjadi

- Program tidak aktif di listing resmi → buang dari daftar.
- Fee > reward realistis → lewati (fee tidak menghalangi hunt, tapi masuk hitungan).
- Permukaan berbayar tidak terjangkau → skor turun, jangan dipaksa.

## 1. Alur (berurutan, jangan dibalik)

1. **Kumpul (triase awal)**— program aktif dari listing resmi platformnya.
2. **Saring**— scope, impacts, fee/KYC, crowd, delta segar.
3. **Skor**— `radar.py` mengurutkan dari JSON lokal.
4. **Pilih satu**— fokus dalam; jangan loncat program tanpa perintah operator.
5. **Serahkan ke hunt-methodology**tahap 0 Triase (bukan langsung gali).

## 2. Kalau ketemu ini, kerjakan itu

| Sinyal | Langkah |
|---|---|
| Delta segar | naikkan prioritas, tetap verifikasi listing resmi |
| Crowd besar | reward realistis turun; permukaan auth/fork jadi penentu |
| Fee/KYC | catat sebagai gerbang operator, bukan alasan berhenti menyaring |

| Butuh kueri pencarian siap pakai | references/sumber-radar.md — kueri siap pakai |

## 3. Kode (dijalankan dari folder skill ini)

```bash
# Programs.json: [{"name","reward_max","fee","crowd","fresh_days","scope_units"}]
python3 scripts/radar.py programs.json
python3 scripts/radar.py --self-test
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Skor hanya urutan gali. Kelayakan akhir = listing resmi + permukaan terjangkau.

## 5. Detail

- `references/retro-radar.md`
- `references/sumber-radar.md`
