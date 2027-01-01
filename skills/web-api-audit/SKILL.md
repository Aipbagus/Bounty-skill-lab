---
name: web-api-audit
description: >-
  Audit web/API: otorisasi BOLA/IDOR, auth, SSRF, XSS, GraphQL, race, parser. Muat saat target web/API.
---

# Audit Web/API — inventaris endpoint, lalu otorisasi

Hanya host dan path yang masuk scope, pakai akun canary sendiri.
Aturan main ada di `../../RULES.md`. File ini isinya alur dan perintah
kode saja; penjelasan panjangnya di `references/`.

## 0. Berhenti di sini kalau ini terjadi

- Tidak ada akun canary A/B → permukaan auth 0%, jangan klaim bersih.
- Endpoint di luar scope → tandai, jangan gali kecuali rantai ke dampak in-scope terbukti.
- Satu respons aneh tanpa kontrol → lead, bukan temuan.

## 1. Alur kita (ikut urutan ini)

0. **Triase+scope**— listing, known-issues, kelas fokus (hunt-methodology tahap 0–1).
1. **Scope host/path**— host/path in-scope, aturan akun uji.
2. **Inventaris**— OpenAPI/HAR lokal → daftar endpoint + auth tertulis.
3. **Canary A/B**— dua akun sendiri, objek sendiri.
   // BACA SAJA SEMENTARA: uji A/B antar-identitas tidak dieksekusi
   untuk saat ini — petakan saja, catat belum diuji, lanjut metode lain.
4. **Subset kelas**— otorisasi, auth, SSRF/XSS, GraphQL, race, parser (references/).
5. **Uji berpasangan**— kasus uji vs kontrol negatif, catat status/isi persis.
6. **Artefak**— request/response teredaksi + hash.
7. **Cek gerbang lalu tulis.**

## 2. Kalau ketemu ini, kerjakan itu

| Sinyal | Langkah |
|---|---|
| ID objek / peran | references/kelas-bola-mass.md + api-otorisasi-auth.md |
| GraphQL / race / SSRF | references/api-graphql-race-ssrf.md |
| Browser / file | references/kelas-browser-file.md |
| Federasi / recovery | references/kelas-federasi-recovery.md |
| Parser / injeksi | references/kelas-parser-graphql.md + kelas-logika-injeksi.md |

| Butuh paket uji siap pakai | references/metode-uji.md — paket WA-AUTH/EDGE/XSS/FILE/GQL/CACHE/CRYPTO/PROTO |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/api_inventory.py openapi.json
python3 scripts/api_inventory.py capture.har --json > evidence/endpoints.json
python3 scripts/api_inventory.py --self-test
# Dari folder skill web-api-audit, buat prompt untuk satu kelas:
python3 ../hunt-methodology/scripts/tool_prompt.py prompt web-api-audit WA-SSRF-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Terbukti = akses/dampak menyimpang pada objek canary sendiri + kontrol bersih. Tanpa canary, vonis auth = Belum.

## 5. Detail

- `references/api-alur.md`
- `references/api-graphql-race-ssrf.md`
- `references/api-otorisasi-auth.md`
- `references/api-tooling-bukti.md`
- `references/famili-api-edge.md`
- `references/famili-otorisasi-identitas.md`
- `references/kelas-bola-mass.md`
- `references/kelas-browser-file.md`
- `references/kelas-federasi-recovery.md`
- `references/kelas-kripto-proto.md`
- `references/kelas-logika-injeksi.md`
- `references/kelas-parser-graphql.md`
- `references/kelas-ssrf-xss.md`
- `references/metode-uji.md`
- `references/permukaan.md`
