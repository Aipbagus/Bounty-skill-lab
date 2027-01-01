# Kontes dan Platform

## Playbook kontes (Cantina/Sherlock/Code4rena/CodeHawks + kompetisi Immunefi)

- **Ekonomi duplikat (resmi)**: Cantina Points = Full/(1+0,8×(n−1)) —
  High solo 10 poin vs 4,5 per orang pada 2 penemu vs 2,7 pada 3; solo
  High ≈ 3,7× triple-dup. C4 memakai shares 10/3/1 dengan decay 0,9
  dibagi pro-rata. Sherlock: High = 5× Medium dalam Issue Points.
  Konsekuensi taktis: **nilai ada di root cause yang tidak ditemukan
  orang banyak**, bukan di kecepatan menemukan yang jelas.
- **Juri mengelompokkan per ROOT CAUSE**— satu kesalahan logika yang
  sama di 5 kontrak = 1 temuan berisi 5 instans (juri Sherlock menggabung
  bahkan lintas kategori konseptual, mis. "slippage"). Membelahnya jadi
  banyak laporan tidak menambah poin dan merusak reputasi.
- **README kontes adalah satu-satunya sumber kebenaran**(Cantina);
  komentar kode yang bertentangan kalah. Known-issues list dibaca
  sebelum baris kode pertama.
- **Disiplin irisan**: tetapkan irisan + hipotesis tertulis per irisan;
  tutup tiap irisan dengan putusan (kandidat / bersih / lead lemah +
  alasan) sebelum membuka irisan berikutnya — mencegah jendela habis
  tanpa satu pun area tuntas (pola kerja Everest: 6 irisan, 24 laporan).
- **Validitas CodeHawks**: klaim kabur otomatis ditolak; >85% submisi
  tidak valid = diskualifikasi. Alur dua tingkat: judging komunitas →
  lead judge; argumen rantai-prasyarat ("bug B hanya hidup bila bug A
  ada") harus dinyatakan eksplisit.
- **Bukti sebelum artefak berubah**: dalam kompetisi, tangkap bukti
  (hash, config on-chain, snapshot) di awal — scope dan kode sumber bisa
  berubah/diprivatkan di tengah kontes (terjadi di Azul pada sumber
  prover ZK).

---


## Pola yang terbukti dibayar, 2024–2026

Kelas #1 adalah **presisi**: Cetus $223M (helper overflow rakitan tangan,
konstanta mask salah → pemotongan u256 diam-diam), Balancer V2 ±$120M+
(rounding 8–9 wei yang terakumulasi lewat 65 batchSwap; hidup sejak 2021
melewati 11 audit termasuk Certora), zkLend $9,5M (rounding floor +
inflasi akumulator pasar kosong), Bunni $8,4M (arah rounding berkomposisi
lintas langkah), Resupply ±$10M (inflasi 4626 + rounding LTV ke nol).
Pelajaran mengikat: **audit yang sudah banyak tidak menutup kelas ini**—
cek presisi per jalur dan berkomposisi lintas jalur tetap prioritas
pertama di kode yang memindahkan nilai.

Kelas berikutnya, masing-masing dengan preseden berbayar/terekspoitasi:
- **Validasi oracle & config**: Moonwell (feed rasio diperlakukan sebagai
  USD), Loopscale (jalur verifikasi harga terlewati).
- **Kontrol akses dalam rantai kepercayaan**: KiloEx $7,5M.
- **Reentrancy lintas-kontrak/callback**: GMX v1 ±$40M, Hedgey $45M.
- **Drift pembukuan ganda**: penghitung global vs per-akun menyimpang di
  satu jalur saudara (Alchemix V3, High).
- **Kelengkapan verifikasi**: Movement (tanda tangan diperiksa terhadap
  blob ID terhitung, tapi `blob.id` sendiri tidak pernah diperiksa →
  replay) — cek bahwa SETIAP field yang dipercaya ikut terikat.
- **Divergensi sistem proof & ingest amplifikasi**: klaster Azul (lihat
  modul domain). 16 dari 17 Critical Azul adalah satu root cause
  dekompresi Snappy tanpa batas — magnet duplikat terbesar; diferensiator
  pemenang adalah divergensi proof/derivation + verifikasi config
  on-chain.
- Permukaan 2026 yang diawasi pro: prover/derivation L2, sistem
  intent/solver (ERC-7683; studi arXiv menemukan jalur exhaust likuiditas
  yang profitabel di jembatan intent besar), pool berharga-oracle/
  PropAMM, dan plumbing verifier/restaking (kerugian terbukti KelpDAO
  ±$292M ada di plumbing-nya, bukan math slashing).

---


## Standar per platform (dokumen resmi; diringkas — detail di bawah)

### Immunefi
- Severity **v2.3, 4 tingkat**, tabel terpisah per kategori; klasifikasi
  terutama dari dampak. SC **Critical**= pencurian langsung dana user,
  pembekuan permanen, insolvensi, manipulasi voting governance, minting
  tanpa izin. **High**= pencurian unclaimed yield, pembekuan sementara.
  Tabel program mengalahkan tabel default platform.
- **PoC Web3 wajib kode runnable di fork lokal**; screenshot/pseudocode
  tidak sah. **Menguji di mainnet/testnet publik = ban permanen.**
- Critical umumnya **10% dari dana terdampak langsung**sampai maks
  program; fee platform 10%; "no fix, no pay". Dilarang melebihkan
  severity, placeholder/spam, laporan scanner tanpa dampak, disclosure
  sebelum fix + bayar, multi-akun. Gagal KYC tepat waktu = bayaran
  hangus; KYC per program.



#### How programs work
- Immunefi runs continuous **bug bounty programs** and time-boxed **audit competitions**. Each program page states: assets in scope, an "Impacts in Scope" table, rewards by threat level, whether a PoC is required, and a KYC box at the top of the page.
  - Source: https://immunefi.com/bug-bounty/immunefi/information/ and https://immunefi.com/bug-bounty/thresholdnetwork/information/
- A project is only required to pay if the reported vulnerability is in scope and the project fixes the issue based on the report ("no fix, no pay"); Immunefi charges projects a **10% fee** on bugs found through the platform.
  - Source: https://immunefisupport.zendesk.com/hc/en-us/articles/7762956000913-Working-with-Whitehats-and-Immunefi-FAQs
- A common program-page term for Critical smart contract rewards: the reward is **10% of the funds directly affected**, up to the program's stated maximum (e.g. Immunefi's own program: Critical max $50,000 / min $10,000; High max $10,000 / min $5,000; Medium flat $5,000; Low flat $1,000).
  - Source: https://immunefi.com/bug-bounty/immunefi/information/; https://immunefi.com/bug-bounty/thresholdnetwork/information/

#### Severity classification — Immunefi Vulnerability Severity Classification System v2.3
- Simplified **4-level scale: Critical, High, Medium, Low**, with three separate tables: **Blockchain/DLT**, **Smart Contracts**, **Websites and Apps**. Classification is "largely by the impact" of a successful exploit; a bug "may be downgraded" or rejected if exploitation requires elevated privileges or uncommon user interaction.
  - Source: https://immunefi.com/immunefi-vulnerability-severity-classification-system-v2-3/

**Smart Contracts table (v2.3):**
- **Critical (Level 4):** manipulation of governance voting results; direct theft of any user funds (at-rest or in-motion, other than unclaimed yield); direct theft of any user NFTs (other than unclaimed royalties); permanent freezing of funds; permanent freezing of NFTs; unauthorized minting of NFTs; predictable/manipulable RNG resulting in abuse of principal or NFT; unintended alteration of what an NFT represents; protocol insolvency.
- **High (Level 3):** theft of unclaimed yield; theft of unclaimed royalties; permanent freezing of unclaimed yield; permanent freezing of unclaimed royalties; temporary freezing of funds; temporary freezing of NFTs.
  - Note: individual program/competition tables can subdivide further than the platform default (e.g. an Immunefi audit competition report's table lists temporary freezing of funds ≥24 hours as High and ≥1 hour as Medium) — the program's own table governs for that program.
  - Source (competition example): Firelight Audit Competition Report, published for the Immunefi audit competition programme (report PDF retrieved via search; hosted on a public blob URL rather than immunefi.com, so treat the subdivision as a program-specific variant of the v2.3 default above).
- **Medium (Level 2):** smart contract unable to operate due to lack of token funds; block stuffing; griefing (no profit motive, but damage to users/protocol); theft of gas; unbounded gas consumption.
- **Low (Level 1):** contract fails to deliver promised returns, but doesn't lose value.
  - Source for all four levels: https://immunefi.com/immunefi-vulnerability-severity-classification-system-v2-3/

**Websites and Apps table (v2.3), abbreviated:**
- **Critical:** execute arbitrary system commands; retrieve sensitive data/files from a running server (e.g. /etc/shadow, database passwords, blockchain keys); taking down the application/website; taking state-modifying authenticated actions on behalf of other users without any interaction by that user; subdomain takeover with already-connected wallet interaction; direct theft of user funds or NFTs; malicious interactions with an already-connected wallet.
- **High:** persistent HTML injection without JavaScript; changing sensitive details of other users with up to one click of user interaction; improperly disclosing confidential user information (email, phone, physical address); subdomain takeover without already-connected wallet interaction.
- **Medium:** changing non-sensitive details of other users with up to one click; reflected HTML injection; open redirect.
- **Low:** changing other users' details with significant user interaction; taking over broken/expired outgoing links; temporarily locking a victim out of login; cookie bombing.
  - Source: https://immunefi.com/immunefi-vulnerability-severity-classification-system-v2-3/

**Default out-of-scope impacts (v2.3 page, recommended defaults; actual lists vary per program):** impacts requiring access to leaked keys/credentials; impacts requiring privileged addresses without additional modification of privileges; best practice recommendations; feature requests; phishing/social engineering; for web: theoretical impacts without proof, self-XSS, logout CSRF, missing security headers without demonstrated impact, automated scanner reports without demonstrated impact, SPF/DMARC misconfiguration.
  - Source: https://immunefi.com/immunefi-vulnerability-severity-classification-system-v2-3/

#### PoC requirements
- "PoCs are required by almost all bug bounty programs on Immunefi." The per-program requirement is read from the program page text and severity table (some programs require a PoC only for Critical reports).
  - Source: https://immunefisupport.zendesk.com/hc/en-us/articles/9946217628561-Proof-of-Concept-PoC-Guidelines-and-Rules
- **Web3 PoC** = "runnable code that demonstrates that a bug/vulnerability and impact are real without actually exploiting the vulnerability in a live environment" — e.g. a Hardhat/Foundry test file or an attack contract, run against a **local fork** of mainnet. Screenshots, recordings, step lists, and pseudo-code are **not** acceptable as a web3 PoC. Dependencies/config needed to run it must be stated.
  - Source: https://immunefisupport.zendesk.com/hc/en-us/articles/18722863230353-Web3-PoC-guidelines
- **Exploiting the vulnerability on mainnet or a public testnet as a PoC is prohibited** and "will likely result in you being banned permanently from the platform."
  - Source: https://immunefisupport.zendesk.com/hc/en-us/articles/18722863230353-Web3-PoC-guidelines
- **Web2 PoC** need not be runnable code: a video (unlisted YouTube link + an HTTP request in the report), screenshots, or HTTP requests are acceptable.
  - Source: https://immunefisupport.zendesk.com/hc/en-us/articles/9946217628561-Proof-of-Concept-PoC-Guidelines-and-Rules
- Report format rules: every section of the dashboard report must be filled in (do not put everything in Bug Description); the PoC goes in the Proof of Concept field; reporters must **pick the impact and the asset from the project's lists** — custom impacts/assets are not allowed.
  - Source: https://immunefisupport.zendesk.com/hc/en-us/articles/12435277406481-Bug-Report-Template

#### Rules of engagement (Immunefi Rules)
Platform-wide prohibited behavior for whitehats includes:
- Any testing with mainnet or public testnet contracts — "grounds for an immediate and permanent ban" (all testing on local forks).
- Misrepresenting assets in scope, severity, or impacts.
- Submitting a report with no PoC or an incomplete PoC where the program requires one.
- Placeholder submissions (vague title, very few details, no reproducible steps); spam/very low-quality reports; AI-generated/automated scanner reports lacking the required impact information.
- Publicly disclosing a bug report — or even its existence for a specific project — before it has been fixed and paid; disclosure must follow the project's Responsible Publication Policy category.
- Creating multiple accounts; submitting duplicates of one's own report to claim additional rewards; reporting an already publicly disclosed bug.
- Routing around Immunefi (negotiating with a project outside the dashboard is invalid); submitting via any channel other than the Immunefi platform.
- Failing to provide KYC information necessary for payment "within a reasonable length of time" — may result in forfeiture of payment; providing inauthentic KYC information is prohibited.
- Sanctions: temporary suspension or permanent ban; for whitehats also forfeiture/loss of access to reports and zero payout.
  - Source: https://immunefi.com/rules/
- Default prohibited activities also listed on the v2.3 page: testing with pricing oracles or third-party smart contracts; phishing/social engineering; DoS attacks against project assets; automated testing generating significant traffic; public disclosure of an unpatched vulnerability in an embargoed bounty.
  - Source: https://immunefi.com/immunefi-vulnerability-severity-classification-system-v2-3/

#### KYC / payment notes
- KYC is **not required by default**; it is per-project and, if required, is "clearly stated" on the program page (KYC box). Immunefi conducts KYC on behalf of projects; standard documentation: a valid passport or national ID (photo/scan) and proof of address (typically a utility bill). For invite-only programs, KYC is conducted before the program launches.
  - Source: https://immunefisupport.zendesk.com/hc/en-us/articles/7762956000913-Working-with-Whitehats-and-Immunefi-FAQs
- Three KYC levels are defined in Immunefi's help center: **Level 1** — real name and address; **Level 2** — name, address, and tax information; **Level 3** — name, address, and government ID number. Verification is performed by third-party provider Onfido; the whitehat receives the KYC link after the report is confirmed. A project that requires KYC may deny payment if the whitehat does not complete it.
  - Source: https://immunefisupport.zendesk.com/hc/en-us/articles/18327648101649 (article content read via a public mirror of the Immunefi help center; the three-level list itself was not re-read on zendesk.com in this session — treat the level list as **partially UNVERIFIED**.)
- Separately from payment KYC, the same article describes a one-time **proof-of-humanity identity verification** for new accounts (via Human Passport or Skin in the Game) required before submitting reports. **UNVERIFIED** on zendesk.com directly (read via the same mirror).

---

### Bugcrowd
- **VRT = baseline prioritas P1–P5, bukan tabel dolar**; bayaran per
  program; researcher menerima 100%. Brief membawa safe harbor standar
  dan batas otomasi sendiri (contoh resmi maks 5 req/detik) — selalu
  baca brief, bukan asumsi platform. Disclosure hanya dengan izin
  eksplisit lewat opsi submission.



#### Vulnerability Rating Taxonomy (VRT)
- The VRT is Bugcrowd's published resource "outlining Bugcrowd's baseline priority rating, including certain edge cases, for common vulnerabilities." It is maintained openly; improvement suggestions are taken via GitHub (bugcrowd/vulnerability-rating-taxonomy).
  - Source: https://bugcrowd.com/vulnerability-rating-taxonomy
- Priorities run **P1 (highest) to P5 (lowest)** and are a **baseline**: "The recommended severity, from P1 to P5, is a baseline" — programs may rate a given bug differently (the VRT usage guide explicitly notes internal teams may assess P4/P5-designated bugs differently, and researchers are encouraged to submit with clear communication if they believe the baseline doesn't fit).
  - Source: https://bugcrowd.com/vulnerability-rating-taxonomy/1.5.pdf (VRT document v1.5, 2018, hosted on bugcrowd.com; the taxonomy itself is versioned continuously on GitHub)
- Examples listed at **P1** in the VRT document: Server-Side Injection — Remote Code Execution (RCE); SQL Injection; XML External Entity Injection (XXE); Broken Authentication and Session Management — Authentication Bypass; Server Security Misconfiguration — Using Default Credentials.
  - Source: https://bugcrowd.com/vulnerability-rating-taxonomy/1.5.pdf
- **Payout mapping:** the VRT assigns baseline priorities, not dollar amounts — the VRT document contains no fixed $ values per priority. Reward amounts are set per program. Bugcrowd's FAQ states: "Bugcrowd pays researchers 100% of the bounties earned."
  - Sources: https://bugcrowd.com/vulnerability-rating-taxonomy/1.5.pdf; https://www.bugcrowd.com/faqs/
  - Specific dollar ranges per P-level circulating in third-party guides are **UNVERIFIED** — not published in the official VRT document.

#### Program types
From Bugcrowd's official overview for researchers:
- **Bug Bounty Programs** — "the most common type of program on our platform"; researchers choose how and when to test. Two kinds:
  - **Private** — invitation-only, not published on the public-facing site; researchers who have proven their abilities via public programs get invited.
  - **Public** — publicly listed; any researcher on the platform can join and begin testing immediately.
- **Vulnerability Disclosure Programs (VDPs)** — a reporting channel covering "the entire breadth of a company's internet-facing assets" (catch-all), as opposed to bounty programs tailored to a set of assets. Bugcrowd states VDPs "are not meant to be a 'kudos-only' version of a bug bounty," though its FAQ notes VDP rewards are "most often kudos or points."
- **Next Gen Pen Test (NGPT)** — invite-only; combines free-form testing with a methodology-driven assessment, the latter "typically two weeks."
  - Sources: https://www.bugcrowd.com/blog/bugcrowd-programs-for-researchers-an-overview/; https://www.bugcrowd.com/faqs/

#### Researcher rules / safe harbor stance
- Program briefs on Bugcrowd carry a standard **Safe Harbor** clause. Verbatim core: when conducting research according to the policy, the research is considered "Authorized in accordance with the Computer Fraud and Abuse Act (CFAA) (and/or similar state laws), and we will not initiate or support legal action against you for accidental, good faith violations of this policy"; "Exempt from the Digital Millennium Copyright Act (DMCA)…"; "Exempt from restrictions in our Terms & Conditions that would interfere with conducting security research, and we waive those restrictions on a limited basis…"; "Lawful, helpful to the overall security of the Internet, and conducted in good faith." Researchers must still comply with all applicable laws, and are told to ask Bugcrowd Support for clarification before proceeding if unsure.
  - Source: https://bugcrowd.com/engagements/bugcrowd (Bugcrowd's own program brief); identical wording at https://bugcrowd.com/engagements/ultramobile-public
- Briefs state: "This engagement follows Bugcrowd's standard disclosure terms." Disclosure of a finding requires explicit permission, requested by selecting the disclosure request option on the submission; some engagements state disclosure "does not allow" public release at all.
  - Source: https://bugcrowd.com/engagements/bugcrowd; https://bugcrowd.com/engagements/cloudinary
- Rules of engagement are set per brief (examples from official briefs: automated tooling capped at max 5 requests/sec and use of @bugcrowdninja.com accounts in the Ultra Mobile brief). These limits are program-specific, not platform-wide.
  - Source: https://bugcrowd.com/engagements/ultramobile-public

---

### HackerOne
- **Gold Standard Safe Harbor**untuk riset good faith (tidak mencakup
  infrastruktur pihak ketiga). Disclosure wajib persetujuan formal;
  non-respons ≠ persetujuan; >30 hari menggantung → eskalasi Support.
- Reputasi mulai 100; Resolved/Triaged **+7**, N/A **−5**, Spam **−10**,
  retest +2. Signal/Impact dihitung setelah >3 laporan/bounty tertutup.



#### Safe harbor — Gold Standard Safe Harbor Statement
- Defines **"Good Faith Security Research"**: accessing a computer "solely for purposes of good-faith testing, investigation, and/or correction of a security flaw or vulnerability," carried out "in a manner designed to avoid any harm to individuals or the public," with the information used "primarily to promote the security or safety" of the class of devices/services accessed.
- An organization adopting it considers Good Faith Security Research "to be authorized activity that is protected from adversarial legal action by us" and waives "any relevant restriction in our Terms of Service ("TOS") and/or Acceptable Use Policies ("AUP") that conflicts with" that standard, for research done with a good faith effort to comply with program guidelines while the program is active.
- Limits stated on the page: "we are not able to authorize security research on third-party infrastructure, and a third party is not bound by this safe harbor statement"; researchers should contact the organization for clarification *before* engaging in conduct that may be inconsistent with Good Faith Security Research.
  - Source: https://docs.hackerone.com/en/articles/8494525-gold-standard-safe-harbor-statement (page updated 2025-08-11)

#### Disclosure guidelines
- Disclosure requires **formal approval from the program team before any disclosure**, "regardless of report status, including Information & Not Applicable." "A non-response or rejection from the program team does not constitute approval."
- Programs declare a **Coordinated Vulnerability Disclosure (CVD) compliance level** (three levels exist in HackerOne's framework), displayed on the program's Security page under Program Highlights, alongside one of three program disclosure settings. Both hackers and program members can request disclosure; if a disclosure request has been pending **more than 30 days** without an update, the hacker should escalate to HackerOne Support.
  - Source: https://docs.hackerone.com/en/articles/8475358-requesting-disclosure

#### Report quality expectations
HackerOne's "Quality Reports" help article prescribes this structure:
1. **Title** — "quickly conveys the nature of the vulnerability."
2. **Steps to Reproduce** — clear, numbered steps, including URLs, affected parameters, and user roles required.
3. **Expected vs. Actual Behavior.**
4. **Impact** — the security implications.
5. **Supporting Material** (screenshots/videos/attachments).
- Reports should be "comprehensive yet concise," with "all the details required to verify and validate your report."
  - Source: https://docs.hackerone.com/en/articles/8475116-quality-reports
- Submission mechanics: the report form asks for asset type, weakness type, and a severity (HackerOne provides a CVSS calculator); the write-up must state what the vulnerability is, steps to reproduce, and the impact. Note on the page: starting **September 21, 2026**, selecting a severity is required when submitting to Bug Bounty, VDP, and Challenge programs that require severity (programs may opt out).
  - Source: https://docs.hackerone.com/en/articles/8473994-submitting-reports

#### Reputation, Signal, Impact
- **Reputation**: "points gained or lost based on report validity," weighted by bounty size and criticality. A profile **starts at 100**; reputation **can't decrease below 0**. High reputation unlocks privileges including eligibility for private program invitations; dropping reputation reduces how many reports can be submitted in a period.
- Reputation changes by closing state (applies to BBP and Challenge programs):
  - Triaged or Resolved: **+7**
  - Duplicate of a resolved report submitted *prior* to that report being made public: **+2**
  - Original already resolved before the duplicate was filed: **0**
  - Informative: **0**; Self-closed N/A: **0**
  - Not Applicable: **−5**
  - Duplicate of a resolved report submitted *after* it was made public: **−5**
  - Duplicate of an N/A report: **−5**
  - Spam: **−10**
  - Participating in retesting a report: **+2**
- Bounties also move reputation, based on the standard deviation from the program's mean bounty; the first 10 bounties paid by a program are all rated BOUNTY_LOW before recalculation.
  - Source: https://docs.hackerone.com/en/articles/8369865-reputation
- **Signal** = average reputation per report; scale **−10 to 7**; represents report validity. **Impact** = average reputation per bounty; scale **0 to 50**; represents report severity. Both are only calculated once there are **more than 3** closed reports / bounties respectively. Signal excludes self-closed, duplicate, and informative reports; Impact excludes self-closed and duplicates and only counts bounty-paying programs. A hacker's Signal from the last 365 days affects program signal requirements. Percentile ranks for both are displayed on profiles.
  - Source: https://docs.hackerone.com/en/articles/8369891-signal-impact

---

### Kontes — Cantina, Sherlock, Code4rena, CodeHawks
- **Cantina**: High 10 poin, Medium 3; rumus duplikat dan aturan jam di
  Playbook Kontes. Plafon grading: rounding murni dan yang butuh admin
  maksimal Low. Semua diskusi temuan hanya di Cantina.
- **Sherlock**: hanya High/Medium; High = kehilangan langsung >1% DAN
  >$10; Medium = >0,01% DAN >$10 atau fungsi inti rusak; likelihood
  diabaikan; duplikat = root cause sama + dampak ≥Medium + jalur valid;
  grup menerima severity tertinggi di grupnya.
- **Code4rena**: 3 tingkat berbasis OWASP, warden + juri bernama,
  laporan publik. Status platform: lihat register belum terverifikasi.
- **CodeHawks (Cyfrin)**: format temuan + bar validitas di tahap alur kita;
  judging dua tingkat (komunitas → lead judge).



#### How contests differ from classic bounties (mechanics visible across the three platforms' official pages)
- **Fixed window, fixed pot:** a sponsor funds a single prize pool ("Pot") for a published scope at a published commit, with a defined start and end date — vs. classic bounties, which are continuous and pay per-finding amounts from a reward table.
- **Judged, not first-come:** after the window closes, judges determine validity and severity of every finding; identical findings are grouped as duplicates and the value of a finding decays or is split as the number of finders grows.
- **Public record:** contests end in a published audit report / leaderboard; classic bounty reports stay private unless disclosure is approved.

#### Cantina
- Competition framework (Cantina's Competitions Terms of Service): before launch, Cantina and the sponsor agree scope, Pot, budget, and schedule; Cantina publishes the Competition Outline (scope, start/end dates, point and reward structure, severity criteria, program-specific rules). Unless the sponsor agreement says otherwise, the sponsor must transfer the Pot to Cantina **at least 48 hours before** the start date, funded in USDC. **Rewards are announced within 45 days of the competition end date** (the "Judgment Period," extendable); results become final once the escalation period has closed.
  - Source: https://www.cantina.security/terms/competitions
- Points system: **High severity = 10 points; Medium severity = 3 points**; Low/Informational/Gas-Optimization findings are assessed on a separate pool where announced. The prize pool is distributed based on points from confirmed findings.
  - Source: https://docs.cantina.security/researchers/participation/competitions; https://docs.cantina.security/standards/judging
- Duplicate scaling (official judging docs): the docs give the formula Points = Full Points / (1 + 0.8 × (n − 1)), where n = number of duplicate submissions, and worked examples for a 10-point High of **4.5 points each at 2 duplicates** and **2.7 points each at 3 duplicates**. Submissions are scored equally regardless of when during the competition they were submitted.
  - Source: https://docs.cantina.security/standards/judging
- Mandatory PoC rule: "By default, all competitions have a mandatory POC rule: All high and medium severity submissions must be accompanied by a coded Proof of Concept **before** the competition ends. This applies only to researchers with a reputation score below 80."
  - Source: https://docs.cantina.security/security-teams/services/competitions
- Finding statuses: **New, Rejected, Duplicate** (same root cause *and* same realistic attack path to the same impact), **Confirmed** (valid, rewarded), **Spam** (irrelevant/low-quality/automated/AI-generated submissions; "can carry reputation and deposit consequences"), **Withdrawn**; an **Escalated** label marks findings a researcher has appealed. All discussion about a finding must happen on Cantina — contacting the client through another channel "may result in the finding being rejected with no reward and a ban from the Cantina platform."
  - Source: https://docs.cantina.security/researchers/participation/competitions
- Escalations: only the original submitter may escalate, with additional justification; an invalid escalation incurs a **$100 penalty** deducted from future competition earnings; Cantina's decision is final.
  - Source: https://docs.cantina.security/standards/judging
- Payments: researchers must complete **KYC** and set + verify a payment (wallet) address to receive payments; team payments are disbursed to team leaders, who distribute to members.
  - Source: https://docs.cantina.security/researchers/participation/competitions

#### Code4rena (C4)
- Official definition (from C4's own published contest reports): "A C4 audit contest is an event in which community participants, referred to as **Wardens**, review, audit, or analyze smart contract logic in exchange for a bounty provided by sponsoring projects." Each contest has a named **judge** ("This audit was judged by …" appears in every report), a defined scope (named contracts and line counts), and a fixed USDC prize pool with fixed start/end times (contest pages show windows starting/ending at 20:00 UTC; listed pools on the official audits page range from a few thousand USDC to $500,000 for the Monad audit).
  - Sources: https://code4rena.com/reports/2024-12-unruggable-invitational; https://code4rena.com/audits
- Severity: "C4 assesses the severity of disclosed findings based on three primary risk categories: **high, medium, and low/non-critical**," using a methodology "based on OWASP standards," with high-level consideration areas: malicious input handling, escalation of privileges, arithmetic, and gas use. Low/non-critical findings and gas optimizations are reported separately from High/Medium findings. Published reports show judges upgrading/downgrading severities with written comments.
  - Source: https://code4rena.com/reports/2022-02-tribe-turbo; https://code4rena.com/reports/2024-12-unruggable-invitational
- **UNVERIFIED (official docs not retrieved):** the exact awarding formula in C4's documentation (commonly summarized in secondary sources as High = 10 shares, Medium = 3 shares with exponential decay across duplicate finders, plus a QA-report pool paid on a curve). docs.code4rena.com pages could not be opened in this session, and secondary sources disagree on the decay constant (0.85 vs 0.9), so the formula is recorded here as unverified.
- **Platform status — UNVERIFIED from an official page:** multiple secondary sources reported in 2026 that Code4rena announced it is winding down (May 2026), with bug bounty customers moved to Immunefi. The official audits page retrieved for this research lists completed audits through May 2026; the wind-down notice itself was not captured from code4rena.com in this session.

#### Sherlock
- Researchers are called **Watsons**. Per Sherlock's official judging guidelines, "Sherlock is exclusively focused on **high and medium-severity findings**."
  - Source: https://github.com/sherlock-protocol/sherlock-v2-docs/blob/2668590b5fd3c5aae6b3120a0e1e7b79524bd673/audits/judging/guidelines/README.md (Sherlock's official documentation repo; same content as docs.sherlock.xyz)
- **High** = direct loss of funds without (extensive) limitations of external conditions, and the loss is **significant**: users lose **more than 1% AND more than $10** of principal or yield; or the protocol loses more than 1% and more than $10 of fees.
- **Medium** = loss of funds requiring certain external conditions or specific states, or a highly constrained loss, where the loss is **relevant**: more than **0.01% AND more than $10** of principal/yield/fees; or the issue breaks core contract functionality. A repeatable 0.01% loss that can be replayed indefinitely is treated as a 100% loss.
- **Likelihood is not considered** when identifying severity or validity.
- DoS/griefing/locking: can be Medium if funds are locked for **more than a week** OR the issue impacts availability of time-sensitive functions; High if both apply. A one-block DoS is Medium only if it disrupts a clearly time-sensitive function.
- Source of truth in judging: the contest README outranks code comments; protocol-defined invariants in the README can make an invariant-breaking issue Medium even with low/unknown impact.
- PoC: recommended for non-obvious/complex issues, precision loss, reentrancy, and gas/revert issues; "If the original report does not include a Proof of Concept (PoC), it will be considered invalid if the issue cannot be clearly understood without one." Front-running-dependent issues are downgraded on chains with a private mempool (High → Medium, Medium → Invalid).
- Duplicates: a report is a duplicate of a target issue only if it identifies (1) the same root cause, (2) at least a Medium impact, and (3) a valid attack/vulnerability path; all duplicates in a group "will be awarded the highest severity identified among the duplicates."
  - Source for all Sherlock judging items above: https://github.com/sherlock-protocol/sherlock-v2-docs/blob/2668590b5fd3c5aae6b3120a0e1e7b79524bd673/audits/judging/guidelines/README.md
- Community (real-time) judging, from Sherlock's docs: roughly **8% of the contest pot** is set aside as judging rewards; judging duration is **(# of issues / 100) days, with a minimum of 2 days**; judging requires **10+ judging signal**, and submitting at least 1 valid issue in a Sherlock contest makes a Watson eligible to judge. Note: these pages sit under a docs path now labelled "deprecated — replaced by audit engine," so current applicability is **partially UNVERIFIED**.
  - Source: https://github.com/sherlock-protocol/sherlock-v2-docs/blob/0a0616a1f2404fcc0bd1a166258d906fa7865ded/audit-contests-deprecated-replaced-by-audit-engine/judging/community-judging.md
- **UNVERIFIED:** Sherlock's current payout-criteria specifics (e.g. any minimum-valid-issues gate or issue-points weights on docs.sherlock.xyz/audits/watsons/meeting-the-payout-criteria) — the official page exists but its body did not render in this session, so no figures from it are recorded here.

---

### VRP vendor langsung (Meta, Google, Microsoft)
Ikuti formulir & CVD vendor itu sendiri; bidik standar "exceptional"
(PoC otomatis, balasan cepat, tanpa disclosure dini). Google memakai
multiplier kualitas 0,8×–1,2×. Untuk Meta: batasan operator tercatat di
`platforms/bug-bounty.md` dan memori — termasuk penghentian B2; jangan
campuradukkan jalur ini dengan pembukaan kembali apa pun tanpa kata
operator.

---


## Contest tactics


### Coverage vs depth under a fixed window (S, composite of practitioner posts)
A workable 7-day contest allocation (secondary playbook synthesis — treat as heuristic):
- **Day 1:** architecture + automated first pass (Slither/Aderyn/Semgrep), read all docs
  and *previous audits*, map contracts, name the 3 most complex/risky contracts.
- **Days 2–3:** deep dive the high-risk areas (oracle integrations, flash-loan paths,
  upgrade mechanisms); **write down every assumption the code makes, then challenge each
  assumption.**
- **Days 4–5:** economic attack modelling — model the protocol as an economic system,
  find misaligned incentives, test with extreme values (flash-loan size, zero values).
- **Days 6–7:** PoC + submission — Foundry test per finding; classify severity carefully
  because over-classification gets downgraded.
  [Hack_web3 BUG_BOUNTY_PLAYBOOK.md, GitHub — third-party synthesis, S]
- Where unique Highs actually come from (same source, matches Trust's method): **spec/
  whitepaper deviations from implementation, cross-contract interactions (most auditors
  read single contracts), economic invariants rather than code bugs, integration edges.**

### Submit immediately vs polish — it depends on the platform's clock rules (P)
- **Immunefi (bounty, not contest):** first reporter has priority; duplicates are decided
  by root cause and only the first submission is rewarded. Submit as soon as the PoC runs.
  [zmettalz/bug-validator criteria-bb.md, summarising Immunefi + Sherlock BB rules]
- **Cantina:** "Submissions are scored equally regardless of when they're submitted
  during the competition" — there is **no first-mover scoring advantage**; the reason to
  submit early and well-written is that teams can give feedback and start fixes. Polish
  is free here; sloppiness is not. [Cantina docs, Judging Processes —
  docs.cantina.security/standards/judging]
- **Sherlock:** duplicates are grouped by root cause and the reward is split among the
  group, so order doesn't protect you — but findings can be edited during the contest,
  and the judging phase has a **48-hour escalation window** after initial judging (you may
  delete/edit your escalation any time before it closes; after that it's final). Budget
  time *after* the contest for judging defence. [Sherlock judging repos, e.g.
  2023-04-hubble-exchange-judging; Sherlock docs]
- **Code4rena:** per gigs.sh's verified guide, "first to file gets a tie-break advantage;
  everyone after dilutes their own share" — file solid findings as they mature rather
  than batching everything to the deadline. [gigs.sh/p/code4rena, verified Q1 2026]

### Duplicate economics — the actual formulas (P)
- **Cantina:** High = 10 pts, Medium = 3 pts. Duplicates scale as
  `Points = Full / (1 + 0.8·(n−1))`: a High found by 2 → 4.5 pts each; by 3 → 2.7 pts
  each. A solo High is worth ~3.7× a triple-duplicated one. [Cantina Judging docs]
- **Code4rena:** High/Medium/Low weighted 10/3/1 shares with a 0.9-decay per additional
  discovery, split pro-rata across finders — a High that 10 other wardens also found pays
  a small fraction of a solo High (solo Highs in a $100k contest can pay $30–50k).
  [slop.sus.cat contest income guide, Mar 2026, S; formula shape corroborated by
  gigs.sh "duplicates penalize each finder"]
- **Sherlock:** pool split pro-rata by Issue Points, High weighted 5× Medium; duplicates
  share their group's points. Solo findings "earn disproportionately more" is the
  platform's own framing. [gigs.sh/p/sherlock; Sherlock docs via search]
- **Strategic consequence (all platforms):** expected value concentrates in findings the
  field will *not* find — the second-order, cross-contract, and spec-deviation bugs —
  not in racing to file the obvious ones everyone sees.

### How judges actually group duplicates (P — judges' own words)
- The unit is the **root cause**, not the symptom or the contract: "all issues that
  identify the same root cause with a valid attack path and impact should be considered
  duplicates." [Sherlock lead judge, Gamma contest report, 2024]
- Sherlock's root-cause grouping explicitly merges: (1) the **same logic mistake** in
  multiple places (e.g. unsafe uint256→uint128 cast everywhere), (2) the **same
  conceptual mistake** (e.g. different untrusted admins able to steal funds), (3) whole
  categories (e.g. missing slippage protection). Different contracts do **not** save a
  finding from being a duplicate. [Sherlock judging discussion, Sentiment V2 report,
  2024, quoting the judging guidelines]
- Cantina's duplicate label is the same doctrine: "same root cause **and** the same
  realistic attack path to the same impact." [Cantina Competition Participation docs]
- **Implication for submission strategy:** if one root cause manifests in 5 places, file
  ONE finding enumerating all instances — five separate filings get merged into one
  group anyway, and the single complete filing is the one judges treat as the main issue.

### Escalation: when it wins, when it loses (P)
Wins — argue **root-cause distinctness** or **criteria text**, with evidence:
- Hubble (Sherlock): a warden's escalation argued a *permanent* DoS (gas-guzzling
  contract as withdrawal recipient) is a different root cause from the *temporary* DoS
  (reentrancy) the judge had grouped it under, and that the lead issue's fix would not
  fix theirs — the winning frame is "different cause + your fix doesn't fix mine."
  [2023-04-hubble-exchange judging repo]
- Sentiment V2 (Sherlock): judge accepted an escalation to regroup ERC-4626-related
  issues under one main issue — escalations also win when they help the judge organise
  the group correctly. [Sentiment V2 final report, 2024]
- Severity escalations that cite the platform's own criteria verbatim (loss thresholds,
  "likelihood is not considered") beat escalations that argue vibes. [Sherlock judging
  issues, passim]
Loses — and costs:
- **Cantina: an invalid escalation costs a $100 penalty** deducted from future earnings;
  only the original submitter may escalate, the escalation must add *new* context or
  justification, and Cantina's decision is final. Escalate only with new evidence, never
  as a free re-roll. [Cantina Judging docs]
- Judges reject severity arguments built on slicing definitions: "please don't try to
  chop definitions so they fit in your argument" (lead judge rejecting a High claim whose
  attack needed "extensive requirements or external states" → stayed Medium).
  [Gamma contest report, 2024]
- At Sherlock, arguing "the attack is expensive/unlikely" to *lower* — or ignoring that
  **likelihood is explicitly not considered** in severity — misreads the criteria both
  ways. Severity = impact against the published thresholds: loss >0.01% AND >$10 of
  principal/yield/fees; a 0.01% loss that **can be replayed indefinitely counts as a 100%
  loss**. [Sherlock Criteria for Issue Validity, quoted in 2025-07-cap judging issue #426]

---

## Base Azul Audit Competition (Immunefi, 21 Apr – 4 May 2026) — cluster anatomy


**Setup.** $250K max pool (pool size set by greatest severity found: Critical → $250K, High → $125K), USDC on Base, **96 ranked researchers**. Target: Base's first independent L2 upgrade after splitting from the OP Stack — the new **multiproof finalization (TEE + ZK via AggregateVerifier)**, the Kona derivation pipeline, and a new consensus client — audited *before* mainnet activation (May 2026). Public index: https://reports.immunefi.com/base — counted from the index: **17 Critical, 10 High, 58 Medium, 48 Low, 20 Insight = 153 disclosed reports**. Program page: https://immunefi.com/audit-competition/audit-comp-base-azul/information/

### Cluster A — Unauthenticated ingest amplification (the duplicate magnet)
**16 of the 17 Criticals are one root-cause family**: unbounded Snappy decompression in the gossipsub message-ID function and `NetworkPayloadEnvelope` decode (v1–v4), executed **pre-validation on unauthenticated P2P messages** — a single crafted message forces a **428 MiB** allocation before any signature/dedup check, OOM-killing every reachable consensus node (reports #74391, #74480, #74513, #74531, #74556, #74620, #74656, #74657, #75246, #75301, #75305, #75469, #75485, #75504, #75554, #75962). Three more duplicates landed at Medium (#74913, #75979, #76092), plus a Brotli variant in flashblock decoding (#75034, Medium). **Lesson: the most grep-able Critical in the hottest ingest path drew ~19 reports — being right was not scarce; the payout was split accordingly.** Sibling liveness Highs: unauthenticated `OutputAtBlock` flood → EngineActor head-of-line blocking halts the sequencer (#76527), detached-task semaphore permit leak starving the EngineActor router (#76497), batcher submit spin-loop (#76494), cross-topic message-ID collision enabling block censorship (#75410), unlimited P2P connections → node isolation (#75371).

### Cluster B — Proof-system divergence (the differentiator)
The ZK/TEE stack disagreed with the canonical chain in at least five independent ways:
- **#75101 (Critical)**: ZK proof executor uses wrong Azul precompile semantics → valid proofs for *invalid* L2 state roots.
- **#75533 (High)**: SP1 prover precompile map drops the Jovian fee cap and Osaka pricing → forged output root, ~10% bridge drain wherever the ZK fast path is active.
- **#75413 (High)**: ZK executor derives `blobBaseFee` from Base's DA-footprint header field instead of the canonical source → invalid output roots (same class at Medium: #74673, #75317, #74760).
- **Config-vs-code mismatch (Medium family)**: deployed `INTERMEDIATE_BLOCK_INTERVAL = 30` vs prover service's hardcoded `DEFAULT_INTERMEDIATE_ROOT_INTERVAL = 10` → 30-block challenge proofs unverifiable (#75113, #75230, #75249, #75354, #75376); non-canonical precompile tables in the ZK program (#75347, #75363, #75616 P256 override, #75627).
- **Range/EndOfSource semantics (Medium family)**: short range proofs accepted as full AggregateVerifier intervals, EndOfSource truncation committing unreached blocks (#75369, #75626, #75972, #76065, #76454, #76470); stateless proof executor mishandling destroyed-and-recreated accounts → roots diverge from EL (#75107, #75288, #75527, #75576, #75950, #76075); Isthmus `withdrawalsRoot` validation skipped for in-memory/unavailable parents (#74864, #75220, #75615, #76294).

### Cluster C — Derivation divergence (deepest single report)
**#76296 by @abn06** (index lists it as *Insight*; the report itself argues Critical impact): **three independent bugs in Kona's derivation pipeline** (headline: Kona validates batcher-supplied `batch.timestamp` instead of consensus-enforced `l1_origin.Time`) each make Kona's TEE attest a wrong output root. Because `PROOF_THRESHOLD = 1` is a **deploy-time immutable** in the AggregateVerifier bytecode (verified on-chain), one TEE proof finalizes the bad root; the SP1 ZK prover runs the *same* buggy `base-consensus-derive` pipeline, so a ZK challenge is structurally impossible; after the 7-day finalization delay the attacker drains `OptimismPortal2` while victims' withdrawals in the corrupted range freeze permanently. Companion: **#75390 by @QED (Medium)** — EL skip-and-continue vs proof-path strict execution on invalid derived sequencer txs makes EL safe roots unprovable.

### Cluster D — Finalization state machine (Low-severity, high-count)
A ~15-report Low family on **AggregateVerifier bond locks**: with `PROOF_THRESHOLD = 2` and only one proof submitted (or a verifier nullified mid-game), `resolve()` reverts on the threshold check while `claimCredit()`'s fallback is gated off the sentinel the first proof moved — proposer bonds lock permanently (#74367, #74385, #74396, #74427, #74495, #74911, #75108, #75296, #75376, #75433, #75488-adjacent). Several are explicitly *residual* variants of a bug a pre-competition audit ("Multiproof Audit 1") had already fixed for one branch — **the fix's sibling branches were the finding**.

### What the winning researchers reportedly did differently
- **Differential, multi-implementation analysis** (@abn06): compared Kona derive vs canonical EL vs SP1 host on the *same inputs* and proved all three provers share the buggy pipeline — turning a "wrong root" bug into an "unchallengeable wrong root" Critical narrative.
- **Verified deployment facts, not just code**: `PROOF_THRESHOLD = 1` and its immutability were confirmed at specific on-chain blocks/in bytecode before claiming single-proof finalization.
- **Pre-empted the downgrade**: the report argues severity under Immunefi's Feasibility Limitations standard (mitigations needing unconventional action can't justify downgrade) and **preserved dependency evidence before the ZK prover source went private mid-contest (24 Apr 2026)**.
- **End-to-end differential PoC** (@QED, #75390): localnet driving live L1 → derivation → EL safe-head, then replaying the identical payload through Base's *production* stateless proof executor + epilogue validation — proof by execution, not by reading.
- **Read the deployment against the code** (Tradi3, #75354): the 10-vs-30 interval bug is invisible in either artifact alone; it exists only between the on-chain parameter and the prover service default.
- **Avoided the magnet**: the unique-root-cause findings (Clusters B–D) faced little duplication; the 16-way duplicated Snappy Critical split its severity points ~19 ways.

**Payout shape.** 96 researchers shared the $250K pool via Immunefi's points formula (plus All-Star/Podium sub-pools). Public profile cards illustrate the spread: #6 (Blobism, 0C/1H/3M) $4,828; #20 (ZeroTrust, 3 Med/Low) $2,404; #35 (Another, 2 Med/Low) $758; #83 (Paludo0x, 1 Med/Low) $44 (immunefi.com profile cards). Combined with Firedancer V1 ($1M pool), the two comps paid **~$750K across 606 paid findings** (≈$1.2K average per paid finding, computed) (Immunefi July 2026 Ecosystem Update, https://docs.immunefi.foundation/july-2026-immunefi-ecosystem-update/). Immunefi's own framing: a serious bug costs **$6,548** to catch in an audit competition vs a **$24.5M** average onchain hack (Immunefi Foundation, Oct 2026 update).

## Competition economics — quantified (duplicate / valid / concentration)


- **Crowding census (Munim/MV2, platform data, Nov 2026; https://www.munimtech.com/research/audit-contest-crowding):** public Sherlock + Cantina contests fell **83%** (76 in 2024 H1 → 13 in 2026 H1) while submissions **rose 24%** (15,787 → 19,614); submissions per contest **208 → 1,509 (7.3×)**; headline prize per submission **$451 → $85 (−81%)**, median-contest prize/submission $260 → $42. **Immunefi audit competitions fell 85%** over the same window (20 in 2024 H2 → 3 in 2026 H1). Code4rena announced its wind-down in May 2026 (confirmed by Immunefi's May 2026 update: its customers/wardens moved to Immunefi, https://docs.immunefi.foundation/may-2026-immunefi-ecosystem-update/).
- **Valid-rate history (Code4rena public findings repos, same census series; https://dev.to/munimv2/audit-contests-got-crowded-once-before-code4rena-2021-2023-2bn8):** the share of High/Medium submissions that became a *distinct valid* finding fell **38.4% (2021 H1) → 3.4% (2023 H2)** — in the median late-2023 audit, ~1 in 33 H/M submissions was unique-valid; the rest were duplicates, downgrades, or invalid.
- **Program-level noise rate:** Immunefi triage **closed 89% of reports sent to Alchemix before they reached the team** (12 months to Oct 2026) — a concrete proxy for the spam/duplicate/invalid share on a live program (Immunefi, https://immunefi.com/solutions/solana/).
- **Payout concentration (Immunefi):** Q1 2026 paid **$7.87M** (+228% QoQ); **a single $3M award was 38% of the quarter and the top 5 reports ≈ $4.5M (57%)** (Immunefi Q1 2026 Ecosystem Update, via https://commandlinux.com/statistics/bug-bounty-program-payouts-by-platform/). July 2026: $2.32M paid in the month, largest single payout $250K; cumulative researcher payouts $143.1M (July update, op. cit.). Reports to Immunefi programs rose **135% in 2025** (Immunefi Solana page) — volume up, value concentrated at the top.
- **Record single awards are old-vintage** (writeups index, op. cit.): Wormhole $10M (uninitialized proxy, 2022), Aurora $6M (2022), Optimism $2M (SELFDESTRUCT infinite mint, 2022), Scroll $1M (bridge message spoofing, disclosed 2025), Balancer $1M (rounding). The 2024–26 era pays more *often*, less *huge* — except infra/L2 targets (Azul-class) and the unnamed $3M Q1 2026 award.

## Contest judging insight (published by the platforms/firms)


### Cantina (Spearbit) — docs.cantina.security/standards/judging + participation docs
- **Scoring**: High = 10 pts, Medium = 3 pts; Low/Info/Gas judged on a separate pool, **quality over quantity**.
- **Duplicates**: same root cause + same realistic attack path + same impact = duplicate. Points scale as `Points = Full / (1 + 0.8 × (n−1))` — 2 dups → 4.5 pts each for a High, 3 dups → 2.7. (A second Cantina doc expresses the same schedule as ≈0.9^(n−1) per-finding scaling; the worked examples agree: 3 dups of a High = 2.7 pts.) A submission counts as a duplicate **only if all three hold**: (1) root cause clearly identified, (2) ≥Medium impact demonstrated, (3) valid attack path (coded PoC, or detailed walkthrough if reputation ≥80). If fixing the root cause kills both findings → duplicates.
- **Judging workflow**: judges group duplicates, filter obvious low/invalid, evaluate against the severity criteria, consult the sponsor for clarification; Cantina internal team has the final say.
- **Escalations**: only the original submitter may escalate, must add new context/justification; **invalid escalation = $100 penalty** from future earnings; Cantina's decision is final. Private comments to judges are supported and recommended for extra context.
- **Source of truth**: the competition README defines intended protocol behaviour — not docs, Discord, or other sources. Known issues and issues fixed publicly before submission are invalid.

### Cyfrin CodeHawks — docs.cyfrin.io/codehawks (Findings Validity, FAQs, live judging threads)
- **Two-tier judging**: community judging first (validity % published), then a **Lead Judge** issues the final verdict with tags and written reasoning, often cross-referencing other findings (e.g. "this drain requires the approval bugs in other issues to be fixed first" — prerequisite chains are considered when grading).
- **Severity definitions used by judges**: High = funds directly or nearly directly at risk; Medium = funds indirectly at risk or protocol functionality/availability disrupted; Low = funds not at risk but a function/state handled incorrectly; Gas and Informational are separate, non-reward-bearing-in-H/M-pool categories.
- **Validity traps** (from Findings Validity doc): submissions relying primarily on AI output without substantial proof are ineligible; Gas/QA/Info are ineligible for H/M rewards regardless of accuracy; >85% invalid rate disqualifies the auditor entirely.
- **Appeals exist and are argued against the written criteria** — successful challenges cite the platform's own severity definitions line-by-line and show the finding fails them (e.g. attack path not straightforward, no direct fund impact), or that a submission conflates two separate issues.

---

## Emerging surfaces pros are watching in 2026


- **L2 prover / derivation systems (strongest signal — it's where Azul's money was).** Multiproof (TEE+ZK) finalization multiplies implementations of one spec: precompile tables per hardfork, fee/blobBaseFee derivation inside provers, intermediate-root interval configs, EndOfSource/range semantics, stateless-executor account lifecycle (destroyed/recreated), and derivation-vs-EL rule splits. Any new L2 upgrade (Base's Beryl/Cobalt already queued) re-opens the whole class. Watch: prover config binding (Azul #75116: proofs for Base Sepolia executable under a forged rollup config).
- **Intent / bridge solvers.** Trust relocates from bridge contracts to off-chain solvers/fillers under ERC-7683, while settlement verification stays per-protocol (QuillAudits, Oct 2026, https://www.quillaudits.com/blog/web3-security/ERC-7683-Intent-Based-Bridges:-Solver-Security-Risks). New attack class with measured economics: **liquidity-exhaustion attacks** on intent bridges — replay simulation over 3.5M intents / $9.24B (Jun–Nov 2025) found deBridge profitably attackable under current parameters (210 historical instances, 80.5% profitable, mean +$286) and byzantine availability suppression feasible against Across/Mayan/deBridge alike (arXiv:2602.17805, Feb 2026). Intent-based *lending* moves the surface again: EIP-712 intent validation, nonce management, and settlement-time revalidation replace pool accounting as the boundary (QuillAudits, https://www.quillaudits.com/blog/lending-borrowing/intent-based-lending-security-risks).
- **Oracle-priced pools / PropAMMs.** PropAMMs already route ~⅓ of Solana swap volume and are growing on Ethereum in 2026; the pool's price is an operator-pushed parameter, so the audit surface is the **update path**: ordering (update must land before takes in the block), staleness behaviour when updates stall (HumidiFi pauses after ~1 slot), operator/feed trust, and closed-source pricing logic (Neuder & Bahrani, ethresear.ch, https://ethresear.ch/t/proprietary-amms-and-ethereum/25543). Formal treatment: oracle-parametrized CFMMs decompose loss into market-lag vs **oracle-error** terms; sufficiently stale/noisy oracles reverse the efficiency gains, and oracle-update sandwiching is a first-class vector (arXiv OP-AMM paper, Sep 2026, https://arxiv.org/pdf/2609.33799.pdf). Permissionless-LP variants (e.g. Metric) add curator/feed trust and **fee-share changes with no timelock** as named risks (Today in DeFi / Castle Labs measurement, https://news.todayindefi.com/p/metrics-propamm-earns-40-apr-and).
- **Restaking & verifier infrastructure.** The verified 2026 datapoint is adjacent rather than slashing-logic: **KelpDAO (a liquid restaking protocol) lost ~$292M to compromised verifier infrastructure** — the bridge/verifier layer, not AVS slashing code (hoge.gg/TRM, op. cit.). Bridges overall were ~42% of May 2026 exploit losses ($28.6M of ~$70M). No major *slashing-accounting* exploit was verified from credible sources in this pass — treat "restaking math" as a watch item, "restaking's verifier/bridge plumbing" as the proven-loss item.
- **Token factories / launchpads.** The IMD checklist (30 exploits of 2025–26) is explicitly framed around contract builds *and token launches* — mint/decimals/supply-integrity checks (A1) exist because launch-time supply bugs keep paying out (op. cit.). Specific named factory exploits were not individually verified in this pass (see register).
- **The meta-surface: AI-flooded submission queues.** With per-contest submissions up 7.3× and platforms diverging on AI-finding rules (ban → admission), triage-side differentiation — runnable PoCs, deployment-fact verification, duplicate-awareness — is now a competitive skill in itself (§3).

## Toolchain

Inventaris alat hidup di dokumentasi instalasi tool yang relevan — skill ini hanya menunjuk, tidak menyalin daftar yang cepat basi. Cek status alat di sana sebelum hunt; alat belum terpasang mengikuti aturan cek-sebelum-install.


## Anti-pattern (riset hunter + firma + pengalaman sendiri)

- Mengirim output scanner sebagai temuan.
- Melaporkan design choice terdokumentasi / known issue — pelanggaran
  disiplin daftar jangan-lapor.
- Membelah satu root cause menjadi banyak laporan.
- Melebihkan severity/dampak — di Immunefi ini pelanggaran aturan.
- Menguji di mainnet/testnet publik atau menyentuh data user asli.
- Eskalasi tanpa bukti baru, atau dengan memotong definisi kriteria.
- Menganggap audit terdahulu yang banyak berarti kelas presisi tertutup.
- Disclosure sebelum izin/fix+bayar; mengabaikan ekonomi reputasi.
- Mengusulkan ulang kandidat yang sudah terbantah tanpa bukti baru.
- Menganggap skill ini sebagai pembukaan kembali testing.


## Register BELUM TERVERIFIKASI (jangan kutip sebagai fakta)

Dari riset platform: daftar 3 level KYC Immunefi (via mirror
help center); angka kriteria payout Sherlock terkini dan keberlakuan
halaman community-judging lamanya; rentang dolar per level P Bugcrowd
dari panduan pihak ketiga. Dari riset PRO: status wind-down
Code4rena kini punya satu sumber sekunder (riset Zealynx, via
lampiran riset SKILL ini) tapi belum dikonfirmasi ke pengumuman resmi C4 —
tetap di register ini; angka "213 temuan Azul" dari brief awal tidak
cocok dengan indeks publik Immunefi (153 laporan disclosed terhitung di
lampiran riset SKILL ini) — pakai angka indeks; detail internal Spearbit
(LSR/SR/ASR) dibaca via ringkasan DeepWiki atas README portofolio, bukan
README mentahnya; SOP Pashov dibaca via cermin/distilasi yang mengkredit
`pashov/skills` (konsisten di tiga cermin independen), bukan repo mentah.
Lisensi persis beberapa tool (Amass, Nmap, gau, SecLists, Hardhat,
per-binary ProjectDiscovery) belum dicek ke file LICENSE masing-masing.
Verifikasi ke sumber resmi spesifik sebelum mengandalkan angka mana pun.
