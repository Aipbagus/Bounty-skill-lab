# Radar Program

Discovery saja; listing platform target tetap otoritas scope.


---

<!-- sumber: skills/hunt/ (../program-radar/SKILL.md)../hunt-methodology/SKILL.md -->

# Bugbounty.fyi — Radar Program & Perubahan Bug Bounty + Pembelajaran

> **AI LOAD INSTRUCTION**: muat untuk discovery dan pemantauan perubahan program (Triase); jangan pernah memakai datanya sebagai otoritas scope/reward — verifikasi selalu ke listing resmi program.

Skill: BugBountyFYI Radar — indeks lintas-platform untuk program baru, perubahan reward/scope, pause/closure, dan materi belajar dari laporan disclosed.
Sumber diperiksa langsung (homepage, /changes, /changes.rss, /platforms, /faq, /about, /method + Product Hunt). Angka cakupan berubah harian — selalu sebut tanggal saat mengutipnya.

## Apa situs ini

- **bugbounty.fyi**— indeks independen, gratis, tanpa akun untuk membaca. Bukan milik platform mana pun; tidak ada penempatan berbayar (klaim About; listing sponsor akan dilabeli "Sponsored").
- Cakupan per 2026-11-28: **28.717 program publik**— 26 platform + 8.193 program self-hosted + 17.730 kontak security.txt; **3.860 program membayar**; ±127.295 target in-scope. Sister site **bugbounty.wiki**: 91.673 laporan publik dari 2.030 program, ditulis ulang langkah demi langkah (request, payload, payout) + learning paths + kelas bug.
- Data hanya dari sumber publik (halaman program platform + interface read-only resminya, halaman kebijakan perusahaan, security.txt RFC 9116, change records publik, daftar CVE). Program privat/invite-only tidak pernah tercantum. Program yang hanya diumumkan via email/media sosial bisa luput.
- Kesegaran: kebanyakan platform dicek **tiap jam**, sebagian tiap 6 jam; security.txt rolling scan ±2 hari per situs. **Perubahan negatif (scope dicabut, reward dipotong, program ditutup) wajib muncul di dua cek berurutan**sebelum tampil; perubahan yang dibatalkan dalam seminggu dihapus sebagai glitch. Volume: ±1.759–2.214 perubahan terkonfirmasi per minggu — firehose; filter di skill ini wajib, jangan pernah meneruskan feed mentah ke operator.

## Titik akses terverifikasi

- Beranda `https://bugbounty.fyi/` — seksi "Fresh to hunt" (launch/scope baru 30 hari), "Highest paying", "Recent changes", perbandingan platform, pintu ke bugbounty.wiki.
- **Feed perubahan: `https://bugbounty.fyi/changes.rss`**— RSS berisi SETIAP perubahan terkonfirmasi (kata FAQ: "the RSS feed carries every confirmed change"; **tidak ada API publik**). Format item: GUID monoton `bbfyi-event-<id>`, pubDate UTC, category, title "Program: ringkasan", link `https://bugbounty.fyi/programs/<slug>`, description berawalan platform ("Immunefi: ...", "Self-hosted: ...", "security.txt: ..."). Category yang teramati: `program_launched`, `program_closed`, `program_paused`, `program_reactivated`, `scope_added`, `scope_removed`, `reward_raised`, `reward_cut`, `safe_harbor_changed`.
- Halaman perubahan manusia: `https://bugbounty.fyi/changes` (dikelompokkan per hari per program).
- Perbandingan platform: `https://bugbounty.fyi/platforms` — **26 platform tercakup**: Sorona, Bugcrowd, HackerOne, Intigriti, HackenProof, Immunefi (145 program open, top $10M, median top $150k, first response 14 hari), Standoff 365, BI.ZONE, Inspectiv, Cantina, BugRap, YesWeHack, SignalFisher, Sherlock, GoBugfree, **Remedy (36 open, top $1M, median top $50k)**, IssueHunt, Bugbase, Compass Security, CertiK, HackZar, AuditOne, PatchDay, Patchstack, huntr, 0DIN. **Guardian Defender TIDAK tercakup**(kontesnya hidup di aplikasi sendiri) — pantauan Guardian tetap manual/terpisah. Code4rena tutup 2026 (klien bountynya diambil alih Immunefi); CodeHawks belum terindeks per-program.
- Direktori program: `https://bugbounty.fyi/programs` dengan filter (membayar, platform, self-hosted, kripto, tanpa KYC, safe harbor, open source). Tempel domain/URL untuk cek apakah sebuah perusahaan membayar dan baris scope mana yang cocok.
- `/faq`, `/method`, `/about` — aturan main data (sumber, konfirmasi dua cek, koreksi via halaman corrections; kontak fyi@bugbounty.social). Kanal lain situs ini: Telegram + X @BugBountyFYI (tidak dipakai Muse; RSS adalah jalur kita).

## Aturan otoritas (mengikat)

bugbounty.fyi adalah **lapisan penemuan + tripwire, BUKAN otoritas**. Mengikuti aturan tetap: listing platform tujuan sendiri (scope, tabel reward, rules di Immunefi/Remedy/HackerOne/dst.) adalah satu-satunya otoritas. Situs ini sendiri menyatakan hal yang sama ("The program's own policy ... is the binding text"). Setiap item radar yang mau ditindaklanjuti wajib diverifikasi di listing resminya sebelum dossier/pipeline apa pun dimulai; jangan pernah mengutip angka fyi sebagai tabel reward final (pelajaran BOB/UFarm: headline menipu — verifikasi mekanisme reward selalu di sumber).

## Pantauan harian (watcher)

- Skrip: `~/workspace/goals/immunefi-bug-bounty-hunting-chain/hidden_files/bugbounty-fyi-watch/fetch_changes.py` (stdlib Python saja; folder watch ini milik goal rantai hunting Immunefi). State: `state.json` di folder yang sama (`last_seen_id` = watermark GUID event).
  - `python3 fetch_changes.py` → JSON item dengan id > watermark + flag `possible_gap` (true bila item tertua di feed sudah melewati watermark+1: sebagian event mungkin terlewat dari jendela feed ±100 item — laporkan celahnya apa adanya, jangan mengarang).
  - `python3 fetch_changes.py --commit` → majukan watermark sesudah laporan terkirim (atau sesudah diputuskan tidak ada yang layak lapor).
  - `--seed` hanya untuk setup awal.
- Alur tiap run: fetch (peek) → terapkan filter relevansi di bawah → jika ada yang lolos, kirim SATU digest berbahasa Indonesia ke chat utama → commit. Jika tidak ada yang lolos: commit diam-diam, tanpa pesan. Jika fetch gagal dua kali: satu baris pemberitahuan kegagalan.

### Filter relevansi (yang WAJIB dilaporkan)

1. **program_launched**di platform kerja operator — Immunefi, Remedy, HackerOne, Sherlock, Cantina, HackenProof, CertiK, Bugcrowd, Intigriti, YesWeHack — atau self-hosted yang Web3/smart-contract / open-source berbayar. (Contoh nilai radar: Lido Lend launch di Immunefi tertangkap feed ini.)
2. **reward_raised**di platform mana pun yang tercakup — langka (di self-hosted: 7 naik vs 1 potong dalam 90 hari) dan menandakan anggaran segar.
3. **reward_cut / program_closed / program_paused / scope_removed**untuk program yang ada di portofolio/antrean aktif operator (Immunefi: antrean re-hunt dan temuan yang belum submit; Remedy: Liquity, Blueberry, Scroll, 1inch, UFarm, BOB, Tokemak, Polygon; HackerOne: Circle, Basecamp). Potongan Threshold Network di Immunefi (Critical contract $150k→$100k) adalah contoh persisnya.
4. **scope_added**di Immunefi/Remedy/platform Web3 lain, terutama program bertop-reward besar — kontrak baru = permukaan segar, duplikat paling sedikit.
5. **safe_harbor_changed → full**di Immunefi/HackerOne (relevan jalur HackerOne-nya).

### Jendela kesegaran target

Untuk PEMILIHAN TARGET dari fyi (dossier/hunt baru), jendela kesegarannya adalah **30 hari terakhir**: launch baru MAUPUN pembaruan (scope ditambah, reward naik, migrasi platform/relaunch) yang berumur ≤30 hari dihitung target segar; yang lebih tua dari 1 bulan berada di luar jendela segar (perubahan portofolio tetap dilaporkan per filter 3, tetapi bukan kandidat target baru). Tanggal launch/update yang sebenarnya WAJIB diverifikasi di platform programnya sendiri sebagai langkah 0 setiap dossier — urutan "Newly launched" fyi bisa berisi program lama yang terindeks ulang (pelajaran: Metric + SP1 tampil "baru" padahal sudah di-hunt penuh sehari sebelumnya), dan "launch" bisa berarti migrasi platform dari program lama (1Password → Intigriti, Beanstalk → Sherlock).

### Yang DITEKAN (jangan dilaporkan)

- Churn `security.txt` (scope_added/removed berplatform "security.txt") kecuali programnya merek dikenal yang membayar.
- Flapping pause/reactivate Intigriti (pola Kinepolis: pause-buka berulang dalam sehari).
- Dump massal pemerintah/CVD (pola NCSC Belanda: satu program +499 domain) dan perubahan domain spam/dewasa (pola xoilac*/90phut*).
- Launch program disclosure-only (tidak membayar) di luar platform kerja.
- Scope change pada program non-bayar atau top-reward sepele di luar portofolio.

### Format digest

Kelompokkan: **Program baru**/ **Reward naik**/ **Scope baru**/ **Berubah di portofolio**(turun/ditutup/pause). Tiap item satu baris: nama program — platform — perubahan satu kalimat — tautan halaman program di fyi. Maksimal ±10 item; jika lebih, prioritaskan urutan filter di atas dan sebut jumlah sisanya dalam satu baris. Tutup dengan satu baris tindak-lanjut yang menyangkut operator saja bila ada (mis. "program X di antreanmu dipotong — dossier perlu cek ulang"), tanpa memulai hunt baru tanpa perintahnya.

## Pemakaian untuk pembelajaran (bugbounty.wiki)

- Pintu dari beranda fyi: Newest reports (yang baru disclosed + payoutnya), Highest paid, Bug classes (XSS/IDOR/SSRF/dst. dengan semua laporan di belakangnya), Learning paths (jalur terurut pemula web → smart contract), Start here.
- Pakai sebagai bahan Phase 1B (belajar dari laporan nyata yang terbayar: request, payload, rantai dampak) sebelum membangun pendekatan target baru — pola yang terbukti, bukan untuk menyalin scope/aturan (otoritas tetap listing program).
- Kutip sebagai materi belajar, sebut tanggal akses; jangan jadikan angka wiki sebagai fakta program terkini.
- Untuk mencocokkan FORMAT laporan sebelum menulis draf submit, pakai skill pendamping `../report-writing/SKILL.md` (tangga pencarian target → platform → kelas bug + FORMAT-CARD.md) — skill ini (radar) menanggung sisi radar/perubahannya, skill itu menanggung sisi format laporannya.

## Batas & kejujuran data

- Feed RSS menampung ±100 event terakhir (±2 hari pada laju saat ini): pantauan harian aman, pantauan yang bolong >2 hari bisa kehilangan event — flag `possible_gap` dari skrip adalah penandanya.
- Angka cakupan platform (jumlah program, top reward) adalah potret tanggal baca; program bisa berubah di antara dua cek situs.
- Item feed adalah agregasi per program per jenis perubahan ("and 15 more") — detail baris scope lengkap ada di halaman program/perubahan, bukan di RSS.


## Kueri siap pakai

Radar tidak memakai isian uji ke target; yang dipakai ulang adalah
kueri pencariannya. Ganti `<kata>` dengan arena/kelas yang dicari,
lalu verifikasi setiap hasil di listing resmi platformnya:

```text
site:immunefi.com/bug-bounty <kata>
site:hackerone.com <kata> bug bounty
site:bugcrowd.com <kata> bug bounty
"<kata>" "bug bounty" "scope" -site:medium.com
"<kata>" "security.txt" OR ".well-known/security.txt"
```

Delta segar dicatat dengan bentuk yang sama tiap kali supaya bisa
dibandingkan antar-hari:

```json
{"program": "<nama>", "platform": "<platform>", "berubah": "<scope|reward|aset>",
 "sebelum": "<ringkas>", "sesudah": "<ringkas>", "tanggal_cek": "<YYYY-MM-DD>",
 "listing_resmi": "<url>", "permukaan_baru": "<unit yang baru bisa digali>"}
```

Hasil kueri adalah daftar calon, bukan kelayakan. Kelayakan tetap
listing resmi + permukaan terjangkau + ekonomi fee/reward.
