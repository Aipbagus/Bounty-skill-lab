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
(`python3 ~/workspace/tools/sqlmap`). Burp tidak dipasang, ZAP
menutup proxy-nya; tooling API terverifikasi di detail tooling.

**Penggalian API berstatus KANDIDAT**sampai menghasilkan (atau
terukur mencegah kesalahan pada) temuan nyata, dicatat
tanggal/target/hasil. Riset `~/workspace/research_notes/api-skill-20261202/`
dan `web2-app-ideation-20261130/`. Pola referensi ditulis ulang sebagai
pola saja (AgntX-Hunter BP5 MIT; famili 13–18 vs OWASP WSTG
CC-BY-SA-4.0 + PayloadsAllTheThings; playbook Cybermes Apache-2.0).
