---
name: hunt-methodology
description: >-
  Master bug bounty hunting workflow — arena scoring, fresh-delta targeting, Google-dork program discovery, dossier, expert learning, recon, deep testing (Web3 smart contract audit, Web2/API, app, AI/LLM), chaining, validation gate, firm-standard reporting. Platforms: Immunefi, Bugcrowd, HackerOne, Cantina, Sherlock, Code4rena, CodeHawks, Remedy, HackenProof, vendor VRP. Classes: accounting, access control, oracle/liquidation, reentrancy, signature replay, upgrade/governance, bridge, BOLA/IDOR, mass assignment, JWT/OAuth/SAML, SSRF, XSS, race condition, GraphQL, cache poisoning, request smuggling, subdomain takeover, CI/CD. Gates: tracker dedup (Gate 8), deprecation (Gate 9), current shipping release (Gate 10), fund-loss class, Impacts in Scope, pay-to-submit fee. Use for ANY bounty task: pilih program, hunt, audit kontrak, validasi temuan, PoC fork, laporan. Pemicu Indonesia: bug bounty, berburu bounty, audit kontrak, temuan, validasi, gerbang, laporan bounty, program baru, delta segar, fee submit.
---

# Metodologi Hunt — satu alur, tidak memutar

**Pengujian berizin saja**: scope program resmi, canary sendiri, lab lokal.
Aturan main: `../../RULES.md`. Detail panjang ada di `references/` — file
ini hanya alur + kode yang dijalankan, supaya tidak memutar.

## 0. Cek bunuh cepat (sebelum gali)

- Program tidak aktif / scope tidak jelas → berhenti, jangan gali.
- Permukaan berbayar (auth/fork/private) tidak terjangkau → catat 0%, jangan klaim bersih.
- Reward realistis < fee + waktu → lewati, kecuali alasan reputasi tertulis.
- Triase keterjangkauan maks 5 request/cek dulu: listing, aset hidup,
  permukaan auth/fork/private, ekonomi fee, known-issues/tracker.

## 1. Alur (berurutan, jangan dibalik)

1. **Scope** — peta in/out, impacts, exclusion, fee/KYC, aturan laporan AI dari listing resmi.
2. **Permukaan** — daftar unit yang benar-benar bisa diuji; yang terblokir ditulis 0%.
3. **Canary** — akun/aset/fork sendiri siap sebelum uji dalam.
4. **Subset metode** — maks ±40, diskor dari permukaan (bukan semua metode).
5. **Uji dalam** — satu invariant per putaran, kontrol negatif selalu pasangan;
   timebox recon 5 menit, parameter/invariant 45 menit, retry maks 2 kali.
6. **Artefak** — perintah/berkas/angka + hash; membaca saja bukan dicoba.
7. **Cek sebelum lapor** — tracker (Gate 8), deprecation (9), rilis shipping (10),
   duplikat sendiri, PoC dua kali, matriks identitas, 8 pertanyaan gerbang
   (`../../RULES.md` §12) bertimer 30d/2m/5m/10m.
8. **Tulis/kirim** — format venue dulu; submit & fee keputusan operator.

## 2. Routing — sinyal → langkah

| Sinyal | Langkah |
|---|---|
| Baru mulai / tersesat | `scripts/hunt.py init` lalu isi scope.md |
| Metode kebanyakan | `scripts/hunt.py checklist` (subset ±40) |
| Klaim terbukti | `scripts/hunt.py artefak` + kontrol negatif |
| Target kontrak/API/app/AI/infra | skill arena pemiliknya, bukan di sini |

## 3. Kode (dijalankan dari folder skill ini)

```bash
python3 scripts/hunt.py init hunt/<program> --program <program>
python3 scripts/hunt.py checklist metode.txt --maks 40 --kata oracle,akses,rounding
python3 scripts/hunt.py artefak evidence/poc-output.txt
python3 scripts/hunt.py self-test
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Terbukti = perilaku menyimpang + dampak in-scope + kontrol negatif bersih +
artefak + PoC dua kali hasil sama. Selain itu Mati (dengan bukti) atau
Belum (dengan alasan). Nol hanya untuk metode yang dicoba. Tutup ronde:
cabut kredensial/token/objek uji yang dibuat dan catat pencabutannya.

## 5. Detail

- `references/katalog.md`
- `references/lengkap.md`
- `references/metode-inti.md`
