---
name: report-writing
description: >-
  Gerbang format laporan per venue, validasi sebelum tulis, kelas fund-loss. Muat otomatis di awal Fase 6 sebelum draf pertama.
---

# Gerbang Laporan — otomatis di awal Fase 6

Berkas ini BUKAN skill terpisah: alur hunt Fase 6 wajib menjalankannya sebelum draf pertama, untuk semua arena dan venue. Bagian Remedy dan katalog format laporan menyatu di sini. Pembuat PDF PoC: `make_poc_pdfs.py` di paket ini.


---

<!-- sumber: skills/hunt/ (../report-writing/SKILL.md)../hunt-methodology/SKILL.md -->

# Riset Format Laporan — Samakan dengan Laporan Disclosed Sebelum Menulis

> **AI LOAD INSTRUCTION**: muat sebelum draf laporan apa pun ditulis (awal Fase 6), tanpa kecuali domain; hasilkan FORMAT-CARD.md dulu, baru menulis.

Skill: Report Format Research — sebelum draf laporan temuan apa pun ditulis, cari dulu laporan disclosed yang serupa di bugbounty.wiki (dari segi target/program, lalu platform, lalu kelas bug) dan ekstrak DNA formatnya, agar laporan kita berformat seperti laporan hunter asli yang terbayar — bukan generik, bukan terasa AI, bukan spam.
Aturan tetap: untuk setiap laporan temuan — semua domain, web3, web2, aplikasi, dan lainnya — cari dulu format report yang serupa dari segi target ataupun platformnya, dan alur pelaporan yang benar-benar sudah diterima, agar format kita tidak dibilang spam/AI dan bukan karangan AI.
Sumber yang diperiksa langsung: `bugbounty.wiki/reports`, satu halaman laporan penuh, `bugbounty.wiki/classes`, dan penjelasan metode di bugbounty.fyi.

## Cakupan & syarat "terbukti diterima" 

- **Berlaku untuk SEMUA laporan, tanpa kecuali domain**: Web3 (smart contract), Web2 (web/API), aplikasi (desktop/mobile), AI/LLM, program email self-hosted, dan kontes audit. Tidak ada laporan yang ditulis dari ingatan format atau dari template buatan sendiri.
- **Dua objek riset, keduanya wajib sebelum draf:**
  - **(A) Alur pelaporan venue** — alur submit yang benar-benar berlaku di venue itu, diriset segar tiap venue (bukan diasumsikan dari ingatan): field form dan urutannya, batas karakter/lampiran, template resmi bila ada, panduan program tentang isi laporan ("what to include"), dan contoh laporan yang platform itu sendiri tampilkan sebagai contoh baik.
  - **(B) Laporan serupa yang terbukti diterima** — laporan disclosed dengan bukti penerimaan (payout tercatat / status accepted / diterbitkan platform sebagai disclosure resmi), dicari lewat tangga di bawah.
- **Hierarki bukti diterima** (catat tingkatnya di kartu format): (1) disclosed + paid di program yang sama; (2) disclosed + paid di platform yang sama; (3) contoh/template resmi yang diterbitkan platform dari laporan yang diterima; (4) write-up/advisory tanpa bukti payout = tingkat terlemah. Pola format yang TIDAK punya bukti diterima di tingkat mana pun berstatus **hipotesis** — boleh dipakai hanya bila tidak ada pilihan lain dan wajib dilabeli sebagai hipotesis di FORMAT-CARD.
- **Uji "bukan karangan AI"**: setiap pilihan struktur di draf kita harus bisa ditelusur ke (A) atau (B) di kartu format. Bagian yang tidak terlacak ke keduanya adalah karangan — hapus, atau justifikasi tertulis di kartu kenapa venue/target ini menuntutnya.

## Kenapa skill ini ada (pelajaran yang sudah dibayar mahal)

- Beefy B6-01 (Immunefi #101822) ditutup sebagai spam 2026-11-28 dengan kalimat proyek: "AI reports, especially without human fact-checking, are prohibited on Immunefi." Mekanismenya nyata — yang membunuhnya adalah versi terdepresiasi (Gate 9) DAN kesan laporan AI tanpa verifikasi manusia.
- BOB A3-01 ditutup spam di Remedy sebagai duplikat. Triager membaca cepat; laporan yang terlihat seperti template massal mati sebelum isinya dinilai.
- Aturan lama yang tetap berlaku dan skill ini operasionalkan: penulisan laporan spesifik dan terukur (fungsi, baris, angka PoC persis), caveat jujur, tanpa template bloat dan tanpa dampak yang dilebihkan .

## Sumber: bugbounty.wiki

- Indeks laporan: `https://bugbounty.wiki/reports` — 91.673 laporan publik dari 2.030 program. Kartu indeks memuat: judul, kelas bug, program, jenis sumber (Write-up / Advisory), tanggal disclosed, payout. Ada filter severity (Any/Critical/High/Medium/Low) dan tampilan Newest / Highest paid.
- Halaman laporan: `https://bugbounty.wiki/r/<slug-program>-<slug-judul>`. Isinya adalah REWRITE oleh situs (dua tab: versi hunter + versi penjelasan pemula) yang dicek passage-by-passage terhadap aslinya; footer "Additional Details" memuat deskripsi satu baris (jenis, kelas, program, payout, tanggal disclosed) + Published/Updated. **Teks asli (write-up penulis atau disclosure platform) ditautkan dari halaman itu dan adalah "the record"** — untuk kecocokan teratas, baca aslinya, bukan hanya rewrite-nya.
- Kelas bug: `https://bugbounty.wiki/classes` — taksonomi tetap yang dipetakan ke CWE, dikelompokkan Beginner/Intermediate/Advanced; tiap kelas punya jumlah laporan + median/top bounty dan halaman kelas berisi penjelasan + semua laporannya. Kelas yang relevan dengan portofolio operator: Smart contract vulnerabilities (1.035 laporan, median tidak ditampilkan), Business logic flaws (10.284; median $1.025), Broken access control (9.517; median $900; top $500k), Race conditions (1.504; median $2.000), Cryptographic weaknesses (993), AI and LLM vulnerabilities (262; median $6.000).
- Batas cakupan, jujur: koleksi miring ke web dan program VRP big-tech (Google/Apple/Meta/Microsoft mendominasi payout teratas); laporan smart-contract ada tetapi lebih tipis dan tanpa median payout. Untuk laporan kontrak Immunefi, wiki adalah pelengkap — gaya laporan firma audit (Spearbit/Zellic/Trail of Bits, sudah di skill hunt) tetap tulang punggungnya.
- Catatan per domain: **Web2** — wiki paling kaya di sini, ditambah disclosed reports di Hacktivity HackerOne yang memperlihatkan format field platform secara utuh. **Web3** — gabungkan wiki (kelas smart-contract) dengan disclosure kontes audit yang diterbitkan platform (Cantina/Sherlock) dan template platform. **Aplikasi** — kelas Mobile app vulnerabilities di wiki (189 laporan) + disclosure program aplikasi yang bersangkutan; untuk program aplikasi self-hosted tanpa form (mis. Minara), alur = instruksi program + contoh email yang diterima. **AI/LLM** — kelas AI and LLM vulnerabilities (262 laporan; median $6.000).

## Tangga pencarian (berhenti saat ≥3 kecocokan kuat terkumpul)

0. **Alur venue dulu** — selesaikan objek riset (A): catat field/urutan/batas/template resmi venue dari listing dan form aslinya. Alur inilah yang menetapkan kerangka; tangga di bawah mengkalibrasi gaya, kepadatan, dan penyajian bukti DI DALAM kerangka itu.
1. **Program/target yang sama** — cari nama program di indeks laporan wiki. Laporan disclosed untuk program yang sama menunjukkan persis apa yang program itu hargai dan bagaimana triagernya membaca.
2. **Platform yang sama + kelas bug yang sama** — mis. laporan Immunefi kelas smart-contract, laporan Remedy, laporan HackerOne kelas access-control. Halaman kelas (`/classes` → halaman kelas) adalah pintu masuknya; saring daftar di dalamnya menurut platform/jenis program.
3. **Kelas bug yang sama + pita severity/payout serupa** — untuk kalibrasi kedalaman bukti pada nilai yang sebanding.
4. **Platform yang sama, kelas apa pun** — gaya rumah platform: urutan field/bagian, panjang lazim, cara dampak dinyatakan.

Untuk tiap kecocokan, buka halaman laporannya; untuk kecocokan peringkat pertama, ikuti tautan ke teks ASLI dan baca itu.

## Kartu format (FORMAT-CARD.md — wajib, disimpan di folder submission temuan)

Ekstrak dari kecocokan, jangan menyalin kalimat apa pun:

- **Alur venue**: field form + urutannya, batas karakter/lampiran, template resmi, panduan isi dari program — beserta sumbernya (URL/halaman program, tanggal akses).
- **Bukti diterima per kecocokan**: payout/status accepted kecocokan dan tingkat hierarkinya (1–4); bila tidak ada bukti diterima, tulis eksplisit "hipotesis — belum ada bukti diterima".
- **Judul**: pola judul kecocokan (komponen + jenis bug + dampak? naratif? CVE?) dan panjangnya.
- **Kerangka**: urutan bagian persis seperti yang dipakai laporan terbayar itu.
- **Kepadatan**: perkiraan panjang, rasio narasi vs bukti (request/response, kode, tx hash, angka).
- **Penyajian bukti**: bentuk artefak yang ditampilkan (pasangan HTTP request/response dengan rahasia `[redacted]`, cuplikan kode seperlunya, hash transaksi, tabel angka) dan di titik mana bukti muncul.
- **Kuantifikasi dampak**: bagaimana dampak diangkakan dan DIBATASI pada yang terbukti; di mana pernyataan fund-loss (direct/indirect/none) akan duduk.
- **Limitasi & prasyarat**: bagaimana laporan asli menyatakan batasannya secara terbuka (contoh pola dari laporan terbayar: "there is no known way around this" — kejujuran seperti ini justru menaikkan kredibilitas).
- **Kalibrasi**: severity + payout kecocokan, dan median kelas dari `/classes`, sebagai cek kewajaran ekspektasi — bukan sebagai janji.
- **Sintesis 5 baris**: kerangka yang akan diikuti laporan KITA, dan bedanya dari kecocokan (karena platform/target kita menuntutnya).

## DNA format laporan terbayar (hasil baca halaman nyata)

Kerangka yang dipertahankan rewrite wiki dari laporan aslinya, dan yang konsisten di laporan bernilai besar:

1. **Context dulu** — sistemnya apa, kenapa permukaan ini penting, satu-dua paragraf; bukan langsung klaim.
2. **Setup / prasyarat eksplisit** — sumber daya dan kondisi yang dibutuhkan dinyatakan sebelum langkah.
3. **Langkah bernomor** — tiap langkah: yang dicoba, artefak nyata (request/response persis, kode yang memikul beban bukti), hasil, dan kenapa langkah itu penting. Skala diangkakan (jumlah item, ukuran byte, jumlah kontrak) — angka persis, bukan kata sifat.
4. **Temuan dinyatakan dengan jumlahnya** — payout/angka dampak menempel pada buktinya, bukan di judul klaim semata.
5. **Limitasi diakui di tempatnya** — yang tidak bisa dilakukan/dibuktikan ditulis plain, di tengah laporan, bukan disembunyikan.
6. **Suara orang pertama yang konkret** — peneliti yang menceritakan pekerjaan nyata; tanpa boilerplate hedging, tanpa paragraf generik yang bisa menempel di laporan mana pun.

## Yang membuat laporan terbaca spam/AI oleh triager (daftar hindari)

- Kerangka identik di semua platform dan semua temuan (satu template untuk Immunefi, Remedy, dan email sekaligus).
- Paragraf dampak yang mengulang judul dengan kata sifat ("critical", "devastating") tanpa angka baru.
- Rekomendasi generik tempelan halaman CWE yang tidak menyentuh kode target.
- Tidak ada artefak persis: tanpa nama fungsi/baris, tanpa tx hash, tanpa angka PoC, tanpa log run.
- Klaim melebihi bukti PoC (kelas fund-loss atau severity di atas yang dibuktikan).
- Ringkasan yang menjanjikan lebih dari isi; caveat disembunyikan di akhir atau tidak ada.
- Pola prosa AI dari daftar humanizer (skill `writing_craft` §10): kontras "bukan X, tapi Y", penutup satu baris yang mengulang poin, pembuka panggung ("mari kita selami"), signifikansi yang digelembungkan, otoritas tanpa nama, dan bold dekoratif pada setiap butir — triager mengenali bentuk-bentuk ini sebelum menilai isi.
- Untuk program yang melarang laporan hasil AI (mis. Guardian Defender): teks prosa apa pun yang ditulis AI untuk disubmit — skill ini tetap wajib menyiapkan formatnya (kartu format + struktur/templat laporan) dan PoC beserta fakta terverifikasi, tetapi operator menulis teks finalnya sendiri dan submit adalah bagian operator; Muse tidak pernah submit ke program seperti itu.

## Aturan tabrakan (siapa mengalahkan siapa)

1. **Format wajib platform mengalahkan pola wiki — dan alurnya diriset segar, bukan diasumsikan.** Remedy: enam header persis + ASCII-only + Title ≤150 / Content ≤15.000 karakter (skill laporan (Remedy)). Immunefi: template + redaksi Impacts in Scope program. HackerOne: struktur field platform. Program yang melarang laporan hasil AI (mis. Guardian): format/templat + PoC + fakta dari Muse, teks final dan submit oleh operator. Email self-hosted (Braavos/Fractal/Minara): "alurnya" adalah instruksi submit program itu sendiri (alamat, subjek, lampiran yang diminta) + contoh laporan email yang terbukti diterima di program serupa; bila keduanya tidak ada, kerangka DNA di atas dan labeli hipotesis di kartu.
2. **Isi mengalahkan format.** Kartu format tidak pernah mengubah fakta, angka, atau kelas fund-loss; ia hanya mengatur penyajian. Gate 8 (dedup tracker) dan Gate 9 (depresiasi) tetap berjalan SEBELUM riset format — jangan memoles temuan yang mati.
3. **Struktur boleh dipinjam, kalimat tidak.** Menyalin kalimat dari laporan disclosed = plagiarisme dan risiko deteksi duplikat/AI; yang dipinjam hanya kerangka, konvensi bukti, dan kalibrasi.

## Alur kerja (gate pra-draf, berlaku untuk setiap laporan)

1. Temuan dinyatakan VALIDATED (PoC lolos + Gate 8/9 bersih) — riset format tidak mendahului validasi.
2. Riset alur venue (objek A), lalu jalankan tangga pencarian; kumpulkan ≥3 kecocokan terbukti diterima (atau catat dengan jujur bila program/platform itu tidak punya laporan disclosed — tangga berhenti di anak tangga terakhir yang menghasilkan, dan kekosongannya dicatat di kartu).
3. Tulis FORMAT-CARD.md di folder submission temuan itu.
4. Draf ditulis mengikuti sintesis kartu + format wajib platform (oleh Muse sebagai paket; kecuali program yang melarang laporan hasil AI: Muse menyerahkan format/templat + PoC + fakta terverifikasi, operator menulis teks finalnya sendiri dan submit adalah bagian operator — Muse tidak submit). Untuk program seperti itu kartu format wajib diperluas jadi panduan submit: Muse mengecek bagaimana dan apa saja yang dibutuhkan untuk melapor di platform/host itu (aturan venue, field wajib, format/batas, pemetaan severity, syarat PoC/bukti, gerbang akun/KYC/fee, tenggat) dan menulis panduan langkah demi langkah berbahasa Indonesia sederhana — urutan isi per field, fakta apa masuk ke mana, lampiran apa, cek terakhir sebelum kirim — agar operator bisa menulis dan submit sendiri.
5. Langkah reviewer memeriksa draf TERHADAP kartu: kerangka cocok? artefak persis hadir? dampak terkuantifikasi dan terbatas? limitasi terbuka? tidak ada kalimat salinan? Bila satu saja gagal, draf diperbaiki sebelum paket dinyatakan siap.
6. **Lewatan humanize terakhir** (dari blader/humanizer v4.0.0 — daftar periksa lengkapnya di skill `writing_craft` §10): jalankan pada prosa draf untuk membunuh pola panggung yang dikenali triager sebagai teks AI — kontras "bukan X, tapi Y", kalimat penutup dramatis satu baris, signifikansi yang digelembungkan ("menandai momen penting", "stands as a testament"), otoritas pinjaman tanpa nama ("para ahli berpendapat"), frasa -ing dangkal yang ditempel ke fakta, kata stok AI (delve, crucial, pivotal), dan sisa wrapper chatbot. Aturan keras lewatan ini: hanya penyajian kata yang disentuh — tidak satu pun fakta, angka, nama fungsi/baris, hash, kutipan, atau kelas fund-loss boleh berubah atau hilang; sesudah lewatan, draf diverifikasi ulang terhadap blok FACTS beku dan kartu format sebelum paket dinyatakan siap.

---

<!-- sumber: skills/hunt/ (../report-writing/SKILL.md)../hunt-methodology/SKILL.md -->

# Remedy Bug Bounty Submissions

> **AI LOAD INSTRUCTION**: muat hanya saat program target berjalan di Remedy, sejak Fase 0 (skor arena memakai tabel Remedy) sampai paket laporan siap; jangan campur listing platform lain untuk proyek yang sama.

## Use only Remedy's own listing

- Treat the Remedy listing for the target program as the sole authority for scope, reward table, rules and status.

- Read scope and the reward table inside hunt.r.xyz before you audit or grade anything, and record the exact repos, commit pins, reward rows and KYC rule in the dossier.

- Never audit against another platform listing for the same project, and never mix its scope, repos or reward table into a Remedy report.

- Check the headline reward against the program table before you rank a target, because headlines can overstate the table by a large amount.

- Ask the user to confirm program status inside his own Remedy account when the public page leaves open versus paused unresolved, and do not submit until that check is done.

- Prioritise the most recently updated Remedy programs first when you choose the next target.

## Mandatory report format (official Remedy form)

Every Remedy report MUST be authored in the shape of the hunt.r.xyz Report Submission form. Free-form report layouts are not acceptable; a format mismatch contributed to a report being closed as spam (BOB A3-01, 2026-11-27).

Form fields and limits:

- **Report Title:** max 150 characters. The severity is a separate form field, so do not burn title characters on a "[Medium]" style prefix.
- **Assets:** dropdown; select the in-scope asset(s).
- **Severity:** dropdown. The form advises using the RVSS 1.0 Calculator.
- **Report Content:** max 15000 characters, rich-text editor. The package REPORT.md IS this field's body (it starts at `## Bug Description`; the title lives in CHECKLIST-SUBMIT.md). Verify the character count programmatically before packaging.
- **Link to the Code Repository** (optional, repeatable) + **Line Number** (optional): pre-fill both in CHECKLIST-SUBMIT.md with the in-scope GitHub repo URL and the primary vulnerable line number.
- **Attachments:** up to 5 files, JPG/PNG/PDF only, max 10MB each -- the package POC.pdf is the attachment.

Report Content template (use these section headers verbatim):

```
## Bug Description
## Impact
## Risk Breakdown
Difficulty to Exploit: <Easy|Medium|Hard>
Weakness: <weakness class name>
Remedy Vulnerability Scoring System 1.0 Score: <score> (<severity band>)
## Recommendation
## References
## Proof Of Concept
```

Content rules per section:

- **Bug Description:** what the bug is and where (contract/function/line), concise and technical.
- **Impact:** what an attacker gains or what breaks, with the measured PoC numbers and honest preconditions/caveats. This section MUST also state explicitly whether loss of funds is possible -- direct drain path, indirect stepping-stone only, or not possible -- with the basis in one or two sentences (standing rule; the same statement is mandatory in every finding summary on every platform, see the hunt skill, Fase 5).
- **Risk Breakdown:** the three template lines above are mandatory. RVSS 1.0 = Remedy Vulnerability Scoring System, Remedy's CVSS-based scoring model adapted for Web3 (per Hexens' own Glider write-up); its calculator lives inside the Remedy form and the Glider IDE (glide.r.xyz), and its metric specification is NOT published in any public document. Until it is, fill the score with the CVSS v3.1 base score of the finding's vector as the documented approximation, and add a short "Score basis:" line under the score stating the vector and asking triage to confirm with the in-form RVSS 1.0 Calculator. Difficulty to Exploit and the score must be consistent with the severity selected in the form.
- **Recommendation:** the concrete fix.
- **References:** repo link + pin, affected files/lines, relevant docs or standards.
- **Proof Of Concept:** how to run the code inside the attached POC.pdf (repo, file, command) plus the key observed output. The full source stays in POC.pdf, never pasted into the form.

CHECKLIST-SUBMIT.md for every package must carry the exact form-field values (title, severity, repo link, line number, "attach POC.pdf") so the user only pastes.

## Write report text in plain ASCII only

- Remedy report descriptions accept ASCII characters only . Author every REPORT.md, POC-README.md and checklist in plain ASCII from the start.
- Never use em dashes, en dashes, arrows, approx signs, ellipsis characters or smart quotes in report text. Use the ASCII forms instead: `--`, `-`, `->`, `~`, `...`, `x`, `>=`, `<=`.
- Before packaging, scan every text file in the package for characters above U+007F and replace them; verify the scan is clean before building the POC.pdf.

## Package evidence as PDF first

- Attach only JPG, PNG or PDF files to a Remedy report, and never attach a source, script or binary file.

- Build one POC.pdf for each submittable package, with run instructions and the full PoC source inside the PDF.

- Build the PDFs with the local helper at ~/workspace/bug-bounty/make_poc_pdfs.py, and keep the original PoC sources in the package poc folder for local reference.

- Write a submit guide for each program that names the submit order and tells the user to attach the POC.pdf for each report.

- Grade each finding from the Remedy reward table and the live funds actually at risk, not from the headline maximum.

- Hold a package whose mechanism is validated but whose live condition is absent, and record the trigger that would make it submittable.

## Submit from the user's own browser

- Treat submission as the user's own step, and never submit a report, log in as the user, or ask for a password or one time code.

- Stop retrying a cloud browser login after two failed Turnstile attempts in one session, and switch to the user's own browser with the submit guide instead.

- Give the user the exact paste order, the POC.pdf for each report, and the in account status check, so he can paste each report himself.

- Send each POC.pdf in chat when the user says he cannot download files from the file system.

- Record the submission order and the status check in the package guide, and update the checklist when a package is sent.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with the Custom Connectors and MCPs skill (`custom-connector-setup`), or build a custom connector.

## Websites

- [Remedy](https://hunt.r.xyz/) for the program catalog, scope, reward table and status. Carry the program name into the browser task and verify scope, reward rows and open versus paused status there, noting that the full catalog needs a login.

## Alternatives for better results

- Re-check the Remedy listing in the account before you submit a package that was prepared days earlier, because scope or reward rows can change.

- Keep a validated finding held rather than submitting it against the wrong venue table, and record the venue decision the user needs to make.

---

<!-- sumber: skills/hunt/ (../hunt-methodology/references/katalog.md + berkas arena)06-format-../report-writing/SKILL.md -->
# 06 — Format Laporan: Anatomi, Penyesuaian Venue, Template

Pasangan berkas ini: skill `../report-writing/SKILL.md` (riset format
venue + laporan disclosed terbayar sebelum menulis draf, dengan
FORMAT-CARD.md per paket). Berkas ini merangkum anatomi yang berlaku
umum; **format wajib venue selalu mengalahkan pola umum ini**.

## Kerangka universal laporan yang kuat

| Bagian | Isi yang membantu triase |
|---|---|
| **Judul** | Rumus: **[Aktor/prasyarat] dapat [aksi terlarang] pada [aset/batas] sehingga [dampak].** Contoh: "Anggota tenant dapat membaca invoice tenant lain karena API tidak memeriksa kepemilikan objek." Judul yang menyebut mekanisme + dampak mengalahkan judul yang hanya menyebut kelas ("IDOR di endpoint X"). |
| **Ringkasan** | Aset/versi, kebijakan yang seharusnya berlaku, penyimpangan aktual, siapa yang terdampak. Sebut akar masalah di sini — jangan menundanya sampai lampiran. Untuk Web3 tambahkan kelas kehilangan dana: direct / indirect / none. |
| **Langkah verifikasi / reproduksi** | Lingkungan yang diizinkan, akun/role uji, kondisi awal, **hasil kontrol** (perilaku benar) di samping hasil penyimpangan. Urutan harus bisa ditinjau tanpa akun korban, data nyata, atau tindakan destruktif. Web3: PoC berjalan di fork lokal dengan print per langkah + run kontrol. |
| **Dampak** | Pisahkan tiga lapis: **terbukti** · **batas yang didukung bukti** · **hipotetis**. Nyatakan prasyarat, interaksi korban, hak awal, serta batas kuantitas/durasi/populasi. Angka dampak disalin dari blok FACTS yang dibekukan, bukan diketik ulang dari ingatan. |
| **Bukti** | Artefak terkecil yang menutup klaim: kutipan kode, request/respons tersunting, log berkorelasi, trace, tabel state sebelum/sesudah. Ikat ke versi/commit/block/waktu. Sertakan manifest bukti (hash) pada paket kami. |
| **Remediasi** | Tunjuk kontrol yang hilang dan tempat penegakannya, plus kriteria regresi: "Pembacaan invoice lintas tenant harus ditolak walaupun ID objek valid." |

## Penyesuaian per venue

- **Immunefi-style (Web3):** mulai dari aset *in-scope* dan kategori
  dampak resmi program (pakai daftar Impacts/Assets program apa
  adanya). Cantumkan chain, alamat/versi, block yang dipatok,
  konfigurasi pada snapshot. PoC wajib kode yang berjalan di fork
  lokal mainnet dengan dampak ujung-ke-ujung terukur dan print di
  tiap langkah; uji di mainnet/testnet publik dilarang (ban
  permanen). Pisahkan rugi pengguna, rugi protokol, keuntungan
  penyerang, dan biaya/prasyarat. Jangan menyamakan TVL dengan dana
  yang bisa hilang.
- **HackerOne-style (Web/API):** formulir platform — letakkan aset,
  endpoint/fitur, role, dan harapan vs aktual di depan. Untuk
  otorisasi, pasangan akun uji sendiri lebih meyakinkan daripada
  video panjang. Lampirkan hanya potongan request/respons yang
  dibutuhkan, token dan PII disunting.
- **Email self-hosted:** badan email harus cukup lengkap untuk
  diteruskan ke tim pemilik: komponen, masalah, dampak, bukti
  ringkas, kontak, permintaan konfirmasi penerimaan. Pakai kanal
  disclosure resmi program (SECURITY.md, security@), dan sepakati
  kanal aman sebelum mengirim artefak sensitif. Pola nyata: intro
  email tanpa detail dulu bila program memintanya (kasus Nosana),
  subjek persis seperti diminta program bila ada aturannya (kasus
  Crypto of Thrones: subjek "security").
- **Kontes berpenilaian (Sherlock/Cantina/make.fun-style):** kunci
  commit dan file/baris; kaitkan temuan ke spesifikasi atau invarian
  target; nyatakan asumsi scope; bedakan eksplisit dari *known
  issues*; pilih severity sesuai rubrik kontes. Kelompokkan gejala
  yang berbagi akar masalah dan perbaikan yang sama; pisahkan hanya
  bila kontrol yang gagal memang berbeda.

## Lima penyebab laporan valid diturunkan / ditutup

1. **Klaim dampak melebihi bukti** — crash disebut RCE, sesi sendiri
   disebut account takeover, TVL disebut potensi rugi tanpa
   perhitungan.
2. **Batas izin tidak ditunjukkan** — tidak ada kontrol pembanding,
   kepemilikan objek tidak jelas, atau tindakan ternyata sesuai
   wewenang role pelaku.
3. **Prasyarat dan scope tidak cocok** — build, deployment, aset,
   role, atau kondisi ekonomi yang dibutuhkan tidak berlaku pada
   target yang dinilai (termasuk versi yang sudah deprecated —
   Gate 9).
4. **Bukti sulit diverifikasi** — state awal/akhir, versi, block,
   atau log korelasi tidak ada; bukti hanya video panjang atau
   respons sukses tanpa efek persisten.
5. **Temuan dipecah menurut gejala, bukan akar masalah** — endpoint
   atau klien lain memakai kontrol yang sama dan akan tertutup oleh
   patch yang sama. Untuk membedakan dari duplikat, tunjukkan kontrol
   yang berbeda atau bahwa perbaikan lama tidak menutup jalur baru.

## Template Bahasa Indonesia (untuk venue berbahasa Indonesia / draf kerja)

```markdown
# [Judul: Aktor dapat Aksi pada Aset sehingga Dampak]

## Ringkasan
- Target & versi/commit:
- Aset in-scope:
- Kelas bug (katalog):
- Kelas kehilangan dana (Web3): direct / indirect / none
- Severity yang diusulkan + dasar:

## Kebijakan / spesifikasi yang seharusnya berlaku
[Rujuk spec/docs/aturan program target sendiri, kutip seperlunya.]

## Akar masalah
[Kontrol yang hilang/salah, lokasi file:baris atau endpoint, kenapa
kontrol itu gagal.]

## Langkah reproduksi
1. [Kondisi awal: akun/role uji, state awal terukur]
2. [Aksi penyimpangan]
3. [Hasil aktual]
Kontrol: [aksi yang sama pada objek/role yang sah → hasil yang benar]

## Dampak
- Terbukti: [angka terukur dari PoC/run]
- Batas yang didukung bukti: [...]
- Hipotetis (ditandai sebagai hipotetis): [...]
- Prasyarat & interaksi korban: [...]

## Bukti
- [Artefak: log, trace, request/respons tersunting, hash manifest]

## Remediasi
[Kontrol yang harus ditambah dan tempat penegakannya + kriteria
regresi.]
```

## Template Bahasa Inggris (untuk submisi internasional)

Struktur sama persis, judul mengikuti rumus yang sama. Pemetaan
bagian: Ringkasan → *Summary* · Kebijakan → *Expected behaviour /
specification* · Akar masalah → *Root cause* · Langkah reproduksi →
*Steps to reproduce* (sertakan *Control run*) · Dampak → *Impact*
(pisahkan *Proven* / *Supported bound* / *Hypothetical*) · Bukti →
*Evidence* · Remediasi → *Suggested fix*. Aturan rumah kami untuk
submisi resmi operator: selalu Inggris bersih setara penutur asli,
angka disalin dari blok FACTS, dan tidak ada satu kalimat pun yang
menyalin laporan orang lain (pola format boleh, kalimat tidak).

## Standar paket kami (mengikat, dari skill `hunt` Fase 5–6)

- Blok FACTS dibekukan + manifest bukti SHA-256 sebelum menulis.
- Tingkat validasi dinamai eksplisit: `poc_verified` /
  `replay_stable` untuk Web; fork PoC + kontrol untuk Web3.
- Blok provenans verifikasi (siapa menjalankan apa, kapan, di
  lingkungan apa) dan blok keputusan tercatat (mengapa severity ini,
  mengapa bukan duplikat) menyertai paket.
- Redaksi bukti: tidak ada kredensial, data pengguna lain, atau
  secret apa pun di lampiran.

## Pendalaman ronde 2 — bundel bukti berpasangan

Bundel bukti wajib berisi versi build/fixture, id scope, pasangan
serangan+kontrol satu-variabel, invarian harapan, asersi aktual,
state pra/pasca, dan trace terkorelasi; bundel tanpa kontrol
berpasangan tidak boleh jadi temuan, dan validator menolak bundel
kurang dengan menyebut field-nya. Naik dampak lewat rantai hanya
dengan prasyarat jujur dan state akhir canary terbukti; kelas dana
tidak digelembungkan melebihi rantai yang dibangun. Lab
L-100–L-101.

Ronde 3 triase/negosiasi: judul dampak+prasyarat, rebuttal duplikat
beda material, kuantifikasi dampak, eskalasi prasyarat realistis,
jangkar tabel+preseden, follow-up bernilai+SLA. Lab L-200–L-205.

## Pola ECC (affaan-m/ECC, MIT — ditulis ulang)
Verification loop: cek yang didefinisikan proyek dijalankan dengan
toolchain terpaku (build, tipe, lint, tes, keamanan, diff),
pindai secret hanya mencetak berkas:baris. Gerbang klaim selesai
menolak selesai tanpa bukti cek. Lab L-215..L-216.

## Mutu bukti lab 28 Des 2026 (lab L-223–L-226)

- **L-223 Vonis tiga baris:** cek, runner, bukti dipisah; timeout/dilewati tidak pernah tampil lulus.
- **L-224 Rekap status akhir:** tiap metode tepat satu status; jumlah status = total metode, termasuk sesudah proses dihentikan.
- **L-225 Canary jalur bukti:** fixture lulus + tak pasti sebelum batch; canary gagal menahan vonis.
- **L-226 Manifest + sidik lingkungan:** drift tool/env ditandai ENV_DRIFT, bukan langsung divonis.

## Pendalaman ronde 2b 28 Des 2026 — epoch, 0-RTT, MCP roots

- **Kalibrasi severity buta internal:** Aset/input: dua salinan paket sendiri yang hanya beda satu delta dampak, dinilai scorer/rubrik tanpa tahu pasangan. Kontrol negatif: dua salinan identik mendapat severity sama. Vonis: rubrik dinyatakan tak konsisten bila delta satu variabel menggeser severity >1 tingkat tanpa alasan tertulis; perbaiki rubrik sebelum submit. Batas izin: internal saja, probe tidak pernah disubmit ke program.
- **Flake-rate determinisme PoC:** Aset/input: PoC dijalankan 10× dari fixture bersih yang sama, catat lulus/gagal+sebab. Kontrol negatif: fixture kontrol negatif 10× tetap bersih. Vonis: paket siap hanya bila PoC lulus ≥9/10 dan kontrol 10/10 bersih; di bawah itu laporkan rate apa adanya atau perbaiki harness. Batas izin: fixture/fork/canary sendiri.
