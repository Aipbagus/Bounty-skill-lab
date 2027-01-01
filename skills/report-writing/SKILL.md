---
name: report-writing
description: >-
  Gerbang format laporan per venue, validasi sebelum tulis, kelas fund-loss. Muat otomatis di awal Laporan sebelum draf pertama.
---

# Menulis Laporan — format venue dulu, baru kalimat

Laporan ditulis sesudah buktinya beres, bukan sebelumnya.
Aturan main ada di `../../RULES.md`. File ini isinya alur dan perintah
kode saja; penjelasan panjangnya di `references/`.

## 0. Berhenti di sini kalau ini terjadi

- Venue melarang teks AI → operator menulis final sendiri; skill ini memberi format+fakta+PoC.
- Kontrol negatif belum bersih → belum boleh klaim terbukti/reward.
- Gate 8/8X/9/10 belum dicek → jangan kirim.
- PoC belum dua kali hasil sama / matriks identitas bolong → belum siap tulis.
- Delapan pertanyaan gerbang (`../../RULES.md` §11) belum semua "ya" → tahan.

## 1. Alur kita — tahap 8 Validasi, tahap 9 Laporan

1. **Validasi dulu**— 8 pertanyaan gerbang + Gate 8/8X/9/10 (`RULES.md` §11) sebelum kalimat pertama.
2. **Format venue**— field wajib, batas, severity, syarat PoC dari listing resmi.
3. **Fakta terverifikasi**— fungsi/baris/angka persis dari artefak.
4. **Struktur**— ringkasan, dampak, reproduksi, kontrol negatif, fund-loss, perbaikan.
5. **Cek mesin**— `report_check.py` menolak seksi hilang/placeholder.
6. **Baca sebagai triager**— klaim tidak melebihi PoC; validasi bertimer
   30 detik reality check, 2 menit dampak, 5 menit dedup, 10 menit kualitas.
7. **Kirim**— keputusan operator; fee/submit bukan langkah skill ini.

## 2. Kalau ketemu ini, kerjakan itu

| Sinyal | Langkah |
|---|---|
| Seksi hilang / placeholder | jalankan report_check.py, perbaiki yang ditunjuk |
| Severity ragu | petakan ke impacts in-scope venue, bukan rasa |
| Fund-loss | direct hanya bila drain terbukti; selain itu indirect/none |

| Menampilkan isian uji di laporan | references/bukti-paket.md — menampilkan isian uji |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/report_check.py laporan.md; echo "exit=$?"
python3 scripts/report_check.py --self-test
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Laporan siap hanya bila cek mesin lulus + gerbang 8/9/10 bersih +
8 pertanyaan gerbang semua "ya" + klaim = bukti.

## 5. Detail

- `references/bukti-paket.md`
- `references/format-venue.md`
- `references/standar-laporan.md`
