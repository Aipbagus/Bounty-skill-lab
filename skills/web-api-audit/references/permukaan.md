# Arena Web & API

Checklist 18 famili referensi Web2 (Uji dalam: jalur web HackerOne, aset web
program mana pun, permukaan web pendamping Web3; mempertajam matriks
authZ Uji dalam, bukan menggantikannya), penggalian khusus API, dan
katalog kelas 11–23 + 39. Broken access control kelas terbanyak kedua
di bugbounty.wiki (10.012 laporan, top $500k), IDOR kelas berbayar
paling umum menurut bugbounty.fyi; angka wiki dibaca 4 Des 2026.
Loop penuh, cara kerja seharusnya, pola berhasil, jalur per tahap,
dan pola pertahanan ada di berkas detail di akhir — buka saat menguji
atau menulis rekomendasi kelas itu.

**Permukaan:**(1) identitas/federasi/sesi/pemulihan; (2) API/backend
(REST, GraphQL, RPC, WebSocket, webhook, worker); (3) frontend/batas
browser (XSS/DOM, CORS, CSRF, postMessage, origin).

**Tool dasar lokal:**ZAP (proxy `zap`), `curl`+Python, katana+gau,
httpx, nuclei (lead, bukan bukti), ffuf+SecLists, Dalfox, sqlmap
(`sqlmap`, bila tersedia secara lokal). Burp tidak dipasang, ZAP
menutup proxy-nya; tooling API terverifikasi di detail tooling.

**Penggalian API berstatus KANDIDAT**sampai menghasilkan (atau
terukur mencegah kesalahan pada) temuan nyata, dicatat
tanggal/target/hasil. Pola referensi ditulis ulang sebagai
pola saja (AgntX-Hunter BP5 MIT; famili 13–18 vs OWASP WSTG
CC-BY-SA-4.0 + PayloadsAllTheThings; playbook Cybermes Apache-2.0).

## Kedudukan terhadap skill `hunt` — mendalami, bukan menduplikasi


Skill ini adalah **pendalaman** dari permukaan API yang sudah dipetakan
hunt-methodology dan famili web-api di skill ini:

| Topik | Loop dasar (famili) | Pendalaman (berkas api-*) |
|---|---|---|
| BOLA/IDOR | Famili 1 — loop A/B inti | §4.1 — metodologi sistematis dari spec (BOLABuster), referensi tak langsung, pola disclosed |
| Mass assignment | Famili 2 | §4.5 — diff GET-vs-PATCH, uji nilai valid/invalid, pola field status finansial |
| JWT & token API | Famili 3 | §4.4 — cek normatif RFC 9700/OIDC (MUST vs SHOULD) di atas loop famili 3 |
| GraphQL | Famili 8 | §4.6 — urutan uji penuh, rekonstruksi skema, graph traversal, fingerprinting engine |
| Paritas versi/klien | Famili 13 | §4.8 — pemetaan versi dari inventaris API9 + diff antarversi |
| Asinkron/WebSocket | Famili 16 | §4.7 — penegasan per-pesan + CSWSH, merujuk loop famili 16 |

Yang **tidak** ditulis ulang di sini dan tetap otoritatif di tempatnya:

- **Standar bukti seragam** — hidup di famili web-api skill ini dan berlaku untuk semua famili.
- **Disiplin fase, Gate 8, kelas kehilangan dana, packaging** — hidup di hunt-methodology (alur kita). Berkas api-* mempertajam matriks uji permukaan API; ia tidak mengganti tahap apa pun.
- **Format laporan** — sebelum draf apa pun, skill report-writing tetap wajib dijalankan.

**Kapan dipakai:** target atau irisan target yang permukaannya API —
program Web2 dengan API sebagai aset, baris API di program platform
mana pun, API trading/pembayaran (preseden kebutuhan: HyperLink,
KOMOJU), backend mobile, dan permukaan GraphQL/WebSocket pendamping
target Web3.

## Pendalaman per kelas

Pendalaman tiap kelas API sudah terpetakan ke berkas pemiliknya di skill
ini — baca di sana, jangan salin ulang ke sini:

| Kelas | Berkas pemilik |
|---|---|
| BOLA sistematis (API1) + BFLA (API5) + BOPLA baca (API3) + mass assignment | `api-otorisasi-auth.md`, `kelas-bola-mass.md` |
| Broken authentication & token (API2, RFC 9700, OIDC) | `api-otorisasi-auth.md`, `kelas-federasi-recovery.md` |
| GraphQL dalam + paritas versi/klien (API9) + WebSocket/CSWSH | `api-graphql-race-ssrf.md` |
| Resource consumption & business flow (API4+API6) + race finansial | `api-graphql-race-ssrf.md`, `famili-api-edge.md` |
| SSRF parameter API (API7) + SSPP + unsafe consumption (API10) | `kelas-ssrf-xss.md`, `api-graphql-race-ssrf.md` |
| Urutan uji dan alur pendalaman API | `api-alur.md` |

## Sumber, status kandidat & gerbang promosi

Sumber riset pendalaman API (resmi, praktisi terverifikasi, pola
lapangan, rekon & tooling) beserta daftar yang ditolak saat riset hidup
di `api-tooling-bukti.md`. Statusnya KANDIDAT seperti dinyatakan di atas:
sebuah pola naik status hanya bila menghasilkan, atau secara terukur
mencegah kesalahan pada, temuan nyata di target lapangan — dicatat
dengan tanggal, target, dan hasilnya. Sampai saat itu pola-pola ini
hipotesis kerja bersumber kuat, bukan metode rumah yang terbukti.
