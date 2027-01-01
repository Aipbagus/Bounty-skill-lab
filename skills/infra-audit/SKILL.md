---
name: infra-audit
description: >-
  Audit infra: aset/DNS, CI/CD, edge/cache, DoS. Muat saat target infrastruktur.
---

# Audit Infra — aset, CI/CD, edge; bukti di canary sendiri

Hanya aset yang disebut di scope program. Bukti dibuat di canary sendiri.
Aturan main ada di `../../RULES.md`. File ini isinya alur dan perintah
kode saja; penjelasan panjangnya di `references/`.

## 0. Berhenti di sini kalau ini terjadi

- Aset bukan milik program (scope) → berhenti.
- Bukti hanya konfigurasi terbaca, tanpa dampak → lead.
- Uji DoS ke produksi orang → tidak; canary/lab sendiri saja.

## 1. Alur kita (ikut urutan ini)

0. **Triase+scope**— listing, known-issues, kelas fokus (hunt-methodology tahap 0–1).
1. **Scope aset**— domain/repo/edge in-scope.
2. **Inventaris aset**— DNS, workflow, cache (references/).
3. **Cek lokal**— `infra_check.py` pada workflow/zona yang diunduh.
4. **Canary sendiri**— repo/domain uji untuk membuktikan dampak.
5. **Artefak + gerbang + tulis.**

## 2. Kalau ketemu ini, kerjakan itu

| Sinyal | Langkah |
|---|---|
| DNS / aset | references/aset-dns.md |
| CI/CD | references/cicd-dos.md |
| Edge / cache | references/edge-cache.md |

| Butuh paket uji siap pakai | references/metode-uji.md — paket INFRA-PARSER/CACHE/ASSET/DNS/CICD/DOS |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/infra_check.py .github/workflows/ci.yml
python3 scripts/infra_check.py zone.txt
python3 scripts/infra_check.py --self-test
python3 ../hunt-methodology/scripts/tool_prompt.py prompt infra-audit INFRA-DNS-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Terbukti = dampak terukur di canary sendiri + kontrol bersih; konfigurasi saja bukan vonis.

## 5. Detail

- `references/aset-dns.md`
- `references/cicd-dos.md`
- `references/edge-cache.md`
- `references/metode-uji.md`
- `references/permukaan.md`
