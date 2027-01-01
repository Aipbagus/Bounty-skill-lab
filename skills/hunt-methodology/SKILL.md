---
name: hunt-methodology
description: >-
  Master bug bounty workflow: arena scoring, fresh-delta targeting,
  program discovery, recon, deep testing (Web3, Web/API, app, AI/LLM),
  chaining, validation gates, and reporting.
  Platforms: Immunefi, Bugcrowd, HackerOne, Cantina, Sherlock, Code4rena,
  CodeHawks, Remedy, HackenProof, and vendor VRPs.
  Classes: accounting, access control, oracle/liquidation, reentrancy,
  signature replay, upgrade/governance, bridge, BOLA/IDOR, mass assignment,
  JWT/OAuth/SAML, SSRF, XSS, race condition, GraphQL, cache poisoning,
  request smuggling, subdomain takeover, and CI/CD.
  Gates: tracker dedup (8), public prior-art (8X), deprecation (9),
  current shipping release (10), fund-loss class, impacts in scope,
  and pay-to-submit fee.
  Use for bounty program selection, hunting, contract audits, finding
  validation, fork PoCs, and reports. Indonesian triggers: bug bounty,
  berburu bounty, audit kontrak, temuan, validasi, gerbang, laporan bounty,
  program baru, delta segar, fee submit.
---

# Metodologi Hunt — satu alur, tidak memutar

Ini cara kami berburu. Baca ini dulu sebelum membuka skill arena.
Aturan main ada di `../../RULES.md`. File ini isinya alur dan perintah
kode saja; penjelasan panjangnya di `references/`.

## 0. Berhenti di sini kalau ini terjadi

- Program tidak aktif / scope tidak jelas → berhenti, jangan gali.
- Permukaan berbayar (auth/fork/private) tidak terjangkau → catat 0%, jangan klaim bersih.
- Reward realistis < fee + waktu → lewati, kecuali alasan reputasi tertulis.
- Triase keterjangkauan maks 5 request/cek dulu: listing, aset hidup,
  permukaan auth/fork/private, ekonomi fee, known-issues/tracker.

## 1. Alur kita (berurutan, jangan dibalik)

Detail per tahap + routing + chaining: `references/alur-kita.md`.

0. **Triase**— listing aktif, ekonomi fee/reward, known-issues/tracker
   dibaca pertama, keterjangkauan maks 5 request; pilih 1–2 kelas fokus
   dan rute **lebar**(sapu banyak unit) vs **dalam**(satu invariant).
1. **Scope**— peta in/out, impacts, exclusion, fee/KYC, aturan laporan AI.
2. **Recon**— inventaris mentah aset in-scope; 5 menit/permukaan tanpa
   sinyal → lewati, catat.
3. **Mapping**— unit permukaan, batas kepercayaan, jenis input, sel
   matriks identitas, ledger cakupan (unit % + metode %).
4. **Discovery**— routing input→kelas (ID→otorisasi, URL→SSRF, harga→
   logika/race, dst), lead berperingkat, subset metode maks ±40.
5. **Canary**— akun/objek/fork/data uji sendiri + pasangan kontrol siap
   sebelum uji dalam; permukaan tak terjangkau ditulis 0%.
6. **Uji dalam + prove/escalate**— satu invariant per putaran, kontrol
   negatif pasangan, timebox 45 menit, retry maks 2; chaining hanya
   dari mata rantai terbukti dan tetap in-scope.
7. **Artefak**— perintah/berkas/angka + sha256; PoC dua kali hasil sama;
   membaca saja bukan dicoba.
8. **Validasi**— Gate 8 tracker, 8X prior-art, 9 deprecation, 10 rilis shipping,
   duplikat diri, matriks identitas, fund-loss, 8 pertanyaan gerbang
   (`../../RULES.md` §11) bertimer 30 detik/2 menit/5 menit/10 menit.
9. **Laporan**— format venue dulu (skill report-writing); submit, fee,
   KYC keputusan operator.

Macet → balik mapping/discovery target sama. Metode terblokir → tandai
beralasan, lanjut metode lain. Tidak pindah bounty tanpa perintah operator.

## 2. Kalau ketemu ini, kerjakan itu

| Sinyal | Langkah |
|---|---|
| Baru mulai / tersesat | `scripts/hunt.py init` lalu isi scope.md |
| Metode kebanyakan | `scripts/hunt.py checklist` (subset ±40) |
| Klaim terbukti | `scripts/hunt.py artefak` + kontrol negatif |
| Target kontrak/API/app/AI/infra | skill arena pemiliknya, bukan di sini |
| Input ID/URL/harga/token/file | routing discovery di references/alur-kita.md |
| Lead terbukti, dampak kecil | prove/escalate/chaining, scope dicek ulang tiap lompatan |

| Butuh paket uji (penanda+kontrol) | references/uji-dalam.md — paket uji; isian di skill arena |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/hunt.py init hunt/<program> --program <program>
# Isi scope.md dan canary.md sebelum membuat prompt eksekusi
python3 scripts/hunt.py checklist metode.txt --maks 40 --kata oracle,akses,rounding
python3 scripts/hunt.py artefak evidence/poc-output.txt
python3 scripts/hunt.py self-test
python3 scripts/tool_prompt.py list --arena all
python3 scripts/tool_prompt.py prompt web-api-audit WA-SSRF-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

`tool_prompt.py` menghasilkan prompt per ID kelas dari tabel routing arena.
Prompt hanya dibuat setelah catatan scope dan canary tersedia; prompt itu
tidak mengeksekusi payload. Tool yang dipilih tetap harus diverifikasi,
diizinkan program, dan dibatasi ke canary. Kode lain di `scripts/` hanya
analisis lokal/artefak (tanpa jaringan, tanpa target): keluarannya
lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Terbukti = perilaku menyimpang + dampak in-scope + kontrol negatif bersih +
artefak + PoC dua kali hasil sama. Selain itu Mati (dengan bukti) atau
Belum (dengan alasan). Nol hanya untuk metode yang dicoba. Tutup ronde:
cabut kredensial/token/objek uji yang dibuat dan catat pencabutannya.

## 5. Detail

- `references/alur-kita.md`
- `references/discovery.md`
- `references/katalog.md`
- `references/kontes-platform.md`
- `references/metode-inti.md`
- `references/triase-scope.md`
- `references/uji-dalam.md`
- `references/validasi.md`
