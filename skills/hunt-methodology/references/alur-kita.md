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
| 8 | Validasi | artefak | 8 pertanyaan gerbang, Gate 8/8X/9/10, dedup, fund-loss, matriks identitas | 30 detik/2m/5m/10m |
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

## Urutan hunt efisien (mengikat)

**Scope → permukaan → canary → subset metode → uji dalam →
artefak bukti → cek sebelum lapor → tulis/kirim.**

1. **Scope**dulu: peta in-scope vs out-of-scope resmi, impacts,
   exclusion, fee/KYC/larangan laporan AI. Belum jelas = jangan scan.
2. **Permukaan**: petakan aset yang benar-benar terjangkau dan
   bernilai (terdanai/terauntentikasi), bukan seluruh daftar metode.
3. **Canary**: akun/objek sendiri, fork lokal, atau device uji siap
   sebelum uji dalam. Permukaan belum terbuka dicatat terblokir,
   tidak diklaim bersih; metode terblokir dilewati beralasan.
4. **Subset metode**: maks ±40 metode skor permukaan dari peta scope;
   sisanya tidak dipilih beralasan satu baris, tetap bisa dipakai
   bila permukaan cocok. Metode ditambah untuk menggali lebih
   dalam — penambahan metode tidak mengubah urutan ini.
5. **Uji dalam**: satu invarian/kelas per giliran, kontrol negatif
   wajib, waktu dihabiskan di sini bukan di administrasi checklist.
6. **Artefak bukti**: log tool/fork, diff saldo, respons canary +
   sha256; boolean ketikan saja = belum terbukti. Vonis hanya dari
   artefak, dicatat ke catatan hasil per metode.

Administrasi (checklist penuh, hitungan metode) tidak pernah
mendahului scope/permukaan/canary. Target 100% permukaan bernilai,
bukan 100% metode.


## Pertanyaan pembunuh — sebelum fase apa pun

> **Bisakah penyerang melakukan ini sekarang juga, terhadap pengguna
> nyata yang tidak melakukan hal luar biasa, dan menimbulkan kerugian
> nyata — dana hilang, data bocor, akun diambil alih, kode dieksekusi?**
> Bila tidak: berhenti, catat sebagai lead atau bunuh. "Bisa secara
> teoretis" bukan temuan. Setiap kandidat juga wajib menyebut **kelas
> kehilangan dana**-nya sejak awal: langsung (drain terbukti),
> tidak langsung (melemahkan fondasi, tanpa bukti pencurian), atau
> tidak ada — tidak pernah melebihi yang dibuktikan PoC.

### Tabel bunuh — pola yang mati sebelum jadi temuan

| Pola | Vonis | Gerbang |
|---|---|---|
| "Secara teoretis bisa…" tanpa jalur eksploitasi nyata | Bukan bug; bunuh | Pertanyaan pembunuh |
| Butuh banyak prasyarat luar biasa dari korban | Bukan bug; bunuh | Pertanyaan pembunuh |
| Kode mati / tidak terjangkau | Bukan bug; bunuh | Uji dalam |
| Mekanisme sudah dilaporkan di tracker repo target sendiri | Duplikat; bunuh sebelum paket | Gate 8 |
| Versi in-scope sudah deprecated, walau masih berdana | Risiko spam; bunuh | Gate 9 |
| Sudah diperbaiki di versi yang beredar lewat kanal resmi | Duplikat; bunuh sebelum paket | Gate 10 |
| Impact tidak ada di tabel "Impacts in Scope" program | Lead, bukan temuan | Triase/5 |
| Pengecualian kelayakan menutup kelasnya (mis. dana sendiri saja) | Bukan temuan; cek sebelum angka reward apa pun | Triase |
| "Bisa dirangkai nanti" tanpa rantai yang dibangun | Bangun rantainya dulu (Validasi), baru nilai | Validasi |


## Routing — paket mana dimuat kapan

Jangan memuat semua paket sekaligus; muat sesuai fase dan permukaan.

| Kebutuhan | Paket | Kapan |
|---|---|---|
| Discovery program baru / perubahan scope | `../../program-radar/SKILL.md` | Triase, radar harian |
| Target web3/kontrak | `../../web3-audit/SKILL.md` + Uji dalam skill ini | tahap alur kita |
| Target fitur AI/LLM | `../../ai-audit/SKILL.md` | tahap alur kita |
| Edge/domain/infra | `../../infra-audit/SKILL.md` | tahap alur kita |
| Program berjalan di Remedy | `../../report-writing/SKILL.md` (bagian Remedy) | Triase sampai paket siap |
| Permukaan target API (REST/GraphQL/WebSocket) | `../../web-api-audit/SKILL.md` (bagian API) | tahap alur kita, mendalami web-api-audit |
| Target web/API umum | `../../web-api-audit/SKILL.md` | Uji dalam per famili |
| Target aplikasi (mobile/desktop/ekstensi/wallet) | `../../app-audit/SKILL.md` | tahap alur kita per platform |
| Sebelum draf laporan ditulis | `../../report-writing/SKILL.md` | Awal Laporan, selalu |
| Temuan kelas X ditemukan | Rangkai ke kelas tetangga (Validasi) lalu gerbang Validasi | Setiap kandidat |

Pola desain bagian ini (frontmatter pemicu, load instruction,


## BATASAN KERJA — terkunci, tidak bisa ditawar oleh skill ini

1. **Testing tertutup secara default; dibuka per target hanya oleh kata
   eksplisit operator.**Jalur yang sudah ditutup tetap tertutup sampai ia
   membukanya sendiri: uji Meta AI Session B2 (dihentikan),
   pin XOXNO dan pin Base Everest (keduanya tuntas bersih dan ditutup). Skill ini adalah persiapan dan metode; keberadaannya
   **bukan**izin. Pembukaan selalu menyebut target + batasnya saat itu
   juga (contoh pola yang sah: "audit baca-saja Paxos Labs").
2. **Hanya akun sendiri + data dummy/canary.**Tidak pernah menyentuh akun,
   data, atau aset orang lain. Tidak ada pembuatan akun uji palsu untuk
   mengakali syarat platform (operator tidak bisa membuat akun Whitehat Meta
   dan itu tidak diakali).
3. **Muse tidak pernah mengirim laporan atas nama operator**, tidak pernah
   login sebagai dia, tidak pernah meminta password/OTP. Langkah yang
   butuh akunnya (mengirim laporan, KYC, menautkan wallet) selalu
   langkahnya sendiri; Muse menyiapkan isinya sampai siap kirim.
4. **Tidak ada laporan spekulatif.**Klaim hanya disebut temuan setelah
   lolos Gerbang Validasi (Validasi). Kandidat yang sudah terbantah uji lokal
   tidak diusulkan ulang tanpa bukti baru (preseden: Relay R1, Across
   R1/R2/R3 terbantah fork test).
5. **Biaya selalu izin eksplisit; pemakaian tool di dalam engagement
   adalah penilaian Muse.**Biaya apa pun tetap menunggu persetujuan
   operator. Tetapi di dalam engagement yang SUDAH dibuka operator dengan
   perintah hunting, pilihan dan pemakaian tool — skrip lab101, toolchain
   katalog, install per-tool setelah cek standar — adalah penilaian
   profesional Muse tanpa izin per item, SELAMA sesuai aturan tertulis
   programnya (scope, batas otomasi/rate, teknik terlarang, safe harbor)
   . Di luar engagement yang
   dibuka, tool tetap mati dan aturan izin per item berlaku seperti
   semula. Login baru tetap ditanyakan dulu.
6. **Stop berarti stop.**Instruksi berhenti menutup jalur itu saat itu
   juga dan tetap tertutup sampai operator sendiri membukanya.

---
