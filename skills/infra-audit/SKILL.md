---
name: infra-audit
description: >-
  Audit infra: aset/DNS, CI/CD, edge/cache, DoS. Muat saat target infrastruktur.
---

# Audit Infra — aset, CI/CD, edge; bukti di canary sendiri

**Pengujian berizin saja**: scope program resmi, canary sendiri, lab lokal.
Aturan main: `../../RULES.md`. Detail panjang ada di `references/` — file
ini hanya alur + kode yang dijalankan, supaya tidak memutar.

## 0. Cek bunuh cepat (sebelum gali)

- Aset bukan milik program (scope) → berhenti.
- Bukti hanya konfigurasi terbaca, tanpa dampak → lead.
- Uji DoS ke produksi orang → tidak; canary/lab sendiri saja.

## 1. Alur (tahap alur gabungan hunt-methodology, jangan dibalik)

0. **Triase+scope** — listing, known-issues, kelas fokus (hunt-methodology tahap 0–1).
1. **Scope aset** — domain/repo/edge in-scope.
2. **Inventaris aset** — DNS, workflow, cache (references/).
3. **Cek lokal** — `infra_check.py` pada workflow/zona yang diunduh.
4. **Canary sendiri** — repo/domain uji untuk membuktikan dampak.
5. **Artefak + gerbang + tulis.**

## 2. Routing — sinyal → langkah

| Sinyal | Langkah |
|---|---|
| DNS / aset | references/aset-dns.md |
| CI/CD | references/cicd-dos.md |
| Edge / cache | references/edge-cache.md |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/infra_check.py .github/workflows/ci.yml
python3 scripts/infra_check.py zone.txt
python3 scripts/infra_check.py --self-test
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Terbukti = dampak terukur di canary sendiri + kontrol bersih; konfigurasi saja bukan vonis.

## 5. Detail

- `references/aset-dns.md`
- `references/cicd-dos.md`
- `references/edge-cache.md`
- `references/lengkap.md`
