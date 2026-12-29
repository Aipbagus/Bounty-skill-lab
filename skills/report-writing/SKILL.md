---
name: report-writing
description: >-
  Gerbang format laporan per venue, validasi sebelum tulis, kelas fund-loss. Muat otomatis di awal Fase 6 sebelum draf pertama.
---

# Menulis Laporan — format venue dulu, baru kalimat

**Pengujian berizin saja**: scope program resmi, canary sendiri, lab lokal.
Aturan main: `../../RULES.md`. Detail panjang ada di `references/` — file
ini hanya alur + kode yang dijalankan, supaya tidak memutar.

## 0. Cek bunuh cepat (sebelum gali)

- Venue melarang teks AI → operator menulis final sendiri; skill ini memberi format+fakta+PoC.
- Kontrol negatif belum bersih → belum boleh klaim terbukti/reward.
- Gate 8/9/10 belum dicek → jangan kirim.
- PoC belum dua kali hasil sama / matriks identitas bolong → belum siap tulis.
- Delapan pertanyaan gerbang (`../../RULES.md` §12) belum semua "ya" → tahan.

## 1. Alur (berurutan, jangan dibalik)

1. **Format venue** — field wajib, batas, severity, syarat PoC dari listing resmi.
2. **Fakta terverifikasi** — fungsi/baris/angka persis dari artefak.
3. **Struktur** — ringkasan, dampak, reproduksi, kontrol negatif, fund-loss, perbaikan.
4. **Cek mesin** — `report_check.py` menolak seksi hilang/placeholder.
5. **Baca sebagai triager** — klaim tidak melebihi PoC; validasi bertimer
   30 detik reality check, 2 menit dampak, 5 menit dedup, 10 menit kualitas.
6. **Kirim** — keputusan operator; fee/submit bukan langkah skill ini.

## 2. Routing — sinyal → langkah

| Sinyal | Langkah |
|---|---|
| Seksi hilang / placeholder | jalankan report_check.py, perbaiki yang ditunjuk |
| Severity ragu | petakan ke impacts in-scope venue, bukan rasa |
| Fund-loss | direct hanya bila drain terbukti; selain itu indirect/none |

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

- `references/lengkap.md`
