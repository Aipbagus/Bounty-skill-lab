# Alur Kita — cepat menemukan sinyal, ketat memberi vonis

Satu alur untuk semua arena. Bagian depan (triase→discovery) mengejar
sinyal secepat mungkin; bagian belakang (canary→laporan) tidak boleh
dilonggarkan: artefak, kontrol negatif, gerbang dedup, kelas fund-loss.
Aturan main: `../../../RULES.md`.

## Sepuluh tahap

| # | Tahap | Masukan | Keluaran wajib | Timebox |
|---|---|---|---|---|
| 0 | Triase | listing resmi | layak/tidak + alasan, 1–2 kelas fokus, rute lebar/dalam | 5 request/cek |
| 1 | Scope | listing resmi | peta in/out, impacts, exclusion, fee/KYC, aturan laporan AI | — |
| 2 | Recon | aset in-scope | inventaris mentah (endpoint/kontrak/paket/aset/fitur) | 5 mnt/permukaan |
| 3 | Mapping | inventaris | unit permukaan, batas kepercayaan, jenis input, sel matriks identitas, ledger cakupan | — |
| 4 | Discovery | peta + routing input→kelas | lead berperingkat + subset metode maks ±40 skor permukaan | 45 mnt/invariant |
| 5 | Canary | lead teratas | akun/objek/fork/data uji sendiri siap, pasangan kontrol | — |
| 6 | Uji dalam + prove/escalate | invariant + canary | penyimpangan terukur atau mati beralasan; rantai hanya dari mata rantai terbukti | 45 mnt, retry maks 2 |
| 7 | Artefak | hasil uji | perintah/berkas/angka + sha256, PoC dua kali hasil sama | — |
| 8 | Validasi | artefak | 8 pertanyaan gerbang, Gate 8/9/10, dedup, fund-loss, matriks identitas | 30d/2m/5m/10m |
| 9 | Laporan | temuan tervalidasi | format venue, cek mesin lulus, keputusan submit/fee/KYC operator | — |

Tutup ronde (bukan tahap hunt): cabut kredensial/token/objek uji yang
dibuat, catat catatan hasil, sinkronkan cakupan (unit % + metode dicoba %).

## Rute lebar vs dalam (dipilih di triase)

- **Lebar**: permukaan besar belum dikenal — recon/mapping/discovery
  menyapu banyak unit, tiap unit timebox pendek, lead dicatat semua.
- **Dalam**: satu invariant/kelas digali sampai celah terkecil —
  discovery sempit, uji dalam panjang, chaining dikejar.
- Rute boleh berganti sekali sesudah mapping bila peta membuktikan rute
  awal salah; alasannya ditulis. Bukan alasan pindah bounty.

## Routing discovery — jenis input → kelas uji

| Sinyal input/permukaan | Kelas pertama yang diuji |
|---|---|
| ID objek / peran / tenant | otorisasi (BOLA/IDOR, matriks identitas) |
| URL / webhook / callback | SSRF, redirect, replay |
| Harga / jumlah / saldo / share | logika bisnis, rounding, race, akuntansi |
| Token / sesi / federasi | auth, JWT/OAuth/SAML, recovery |
| File / parser / GraphQL | parser, injeksi, cost fan-out |
| Fungsi external + aset bergerak | akses, akuntansi, reentrancy, oracle |
| Signature / permit / bridge | replay, domain separator, pesan lintas rantai |
| IPC / WebView / updater | batas kepercayaan aplikasi |
| Prompt / RAG / tool AI | injection berdampak tool/data/principal |
| DNS / CI / cache edge | takeover, workflow, cache poisoning |

Routing menentukan urutan subset, bukan vonis. Lead di luar routing
tetap dicatat; metode lemah tetap boleh dipakai bila permukaan cocok.

## Prove, escalate, chaining

1. Buktikan mata rantai pertama pada canary sendiri + kontrol negatif.
2. Eskalasi dampak hanya sejauh yang terukur (fund-loss tidak melebihi PoC).
3. Rantai ke mata rantai berikutnya hanya bila mata rantai sebelumnya
   terbukti dan target rantai masih in-scope; scope dicek ulang tiap lompatan.
4. Rantai putus → vonis mata rantai yang terbukti saja, sisanya Belum.

## Balik tahap (boleh) vs pindah target (tidak)

- Macet di discovery/uji → balik ke mapping/discovery target yang sama
  dengan sinyal baru; permukaan baru ditemukan → mapping ulang unit itu.
- Metode terblokir → tandai beralasan, lanjut metode lain (RULES §2/§10).
- Terblokir kebutuhan manusia (fee/KYC/submit/akun) → dokumentasikan
  sebagai gerbang operator, kerjakan permukaan lain yang bisa dibuktikan;
  tidak pindah bounty tanpa perintah operator (RULES §6).

## Per arena — tahap yang sama, isi berbeda

| Arena | Recon/Mapping | Discovery | Canary/Uji dalam |
|---|---|---|---|
| web3 | kontrak, fungsi, peran, aset | invariant akuntansi/akses/oracle/signature | fork lokal, PoC terukur |
| web/API | endpoint + auth tertulis | routing input→kelas | canary A/B, objek sendiri |
| aplikasi | manifest, permission, exported | IPC/WebView/updater/wallet | device/emulator + akun uji |
| AI | prompt/RAG/tool/memori/keluaran | injection berdampak | pasangan kasus canary vs kontrol |
| infra | aset/DNS/workflow/cache | takeover/CI/edge | repo/domain canary sendiri |

## Berkas workspace per tahap

`hunt.py init` menyiapkan: `triage.md` (0), `scope.md` (1),
`surface.md` recon+mapping (2–3), `discovery.md` lead+subset (4),
`checklist.md` status metode (4–6), `evidence/` artefak (7),
`validation.md` gerbang (8), `verdict.md` vonis + tutup ronde (8–9).

// BACA SAJA SEMENTARA: uji A/B antar-identitas tidak dieksekusi untuk
saat ini — hanya dibaca/dipetakan dan dicatat belum diuji beralasan.
