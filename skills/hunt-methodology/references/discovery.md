# Discovery

## Discovery — Recon: petakan luas sekali, lalu diff

Urutan pasif → aktif, selalu di dalam scope tertulis: seeds → subdomain
pasif lalu aktif/permutasi → resolve → probe HTTP/teknologi/port →
screenshot. Lalu crawl terautentikasi untuk semua peran, kumpulkan JS,
ekstrak endpoint/parameter, URL historis, dokumentasi API/Swagger/skema
GraphQL. Untuk Web3: petakan graf kontrak + peran + aliran dana, dan
**jalankan test suite target lebih dulu**— baseline hijau adalah titik
berdiri (XOXNO: 3.117 test) dan test yang ada memberi tahu invariant apa
yang dianggap penting oleh timnya. Prinsip Katie Paxton-Fear: **tekan
semua tombol secara manual sebelum men-fuzz apa pun.**

Disiplin scope-guard (dari lab101, diperkuat): scope program disalin
**kata per kata**ke dossier (in-scope, out-of-scope, aturan khusus,
batas rate, header identifikasi wajib) — bukan ringkasan dari ingatan;
tidak ada fase aktif terhadap target yang belum terdokumentasi di
dossier; dan scope **dicek ulang kesegarannya**bila kembali ke program
setelah berminggu-minggu (scope berubah; peringatan basi ±30 hari).
Terakhir di fase ini: **fingerprint terhadap watchlist CVE**— bila
tumpukan target cocok dengan produk yang CVE-nya paling sering dibayar
di Hacktivity (Confluence/Jira, Next.js, Langflow, Kibana, PAN-OS,
Grafana, GitLab; skor EPSS dari FIRST sebagai prioritas), uji CVE
spesifik itu secara eksplisit alih-alih hanya mengandalkan scanning
generik; instans tak ter-patch di dunia nyata adalah alasan kelas ini
tetap berbayar.

**Konstanta pacing jalur Web/aplikasi (default — berlaku bila program
tidak menetapkan yang lebih ketat; program yang lebih ketat selalu
menang):**probing aktif **≤1 request/detik per host**; **satu prober
aktif per host**pada satu waktu; respons **429 berarti host itu
dihentikan untuk segmen sesi itu dan dicatat sebagai sinyal target**
— bukan putusan blocked atas lead-nya; dan throttling oleh tooling
kita sendiri tidak pernah dilaporkan sebagai perilaku target.
Konstanta ini hanya untuk jalur Web/aplikasi; kerja Web3 berbasis
fork tidak memakainya. (Pola dari AgntX-Hunter/
BP5, pass 2 — pola saja.)

**Closeout fase — tutup sweep sebelum lanjut (mengikat):**recon/sweep
tidak selesai hanya karena waktu habis. Sebelum masuk Uji dalam, audit
handoff-nya: permukaan yang benar-benar terjangkau diukur terhadap
peta (endpoint/kontrak/fungsi yang belum teruji dicatat, bukan
dianggap bersih), setiap lead dan permukaan bernilai tinggi diberi
status eksplisit — teruji, lead terbuka, terblokir dengan sebab, atau
dieksklusi dengan dasar yang bisa dibuktikan (duplikat bentuk lain,
di luar scope menurut teks program, pihak ketiga, artefak parser) —
dan celah yang belum teruji diserahkan tertulis ke fase berikutnya.
Closeout **tidak men-triase dan tidak berburu**: ia tidak menilai
kelayakan temuan (itu Gerbang Validasi Validasi) dan tidak menguji
bentuk baru yang kebetulan terlihat; bentuk itu masuk catatan untuk
Uji dalam. Resource fase ini dilepas eksplisit: sesi/profil browser,
proses latar, dan state akun uji dikembalikan ke keadaan awal atau
dicatat sebagai masih terikat beserta pemiliknya. Handoff yang
menyisakan lead tanpa status adalah handoff gagal — lead yatim tidak
boleh hilang hanya karena fase berganti.

### Coverage ledger (Discovery/3)
Recon dan uji dalam dicatat sebagai ledger unit × batas × kelas kelemahan, tiap unit berstatus eksplisit: belum disentuh, teruji bersih, ada lead, terblokir, atau dieksklusi dengan dasar. Untuk live-test web, ledger WSTG (12 kategori) jadi peta cakupan agar kategori yang belum disentuh terlihat, bukan terlupakan. Ledger ini yang diaudit closeout Discovery dan diperbarui selama Uji dalam; klaim cakupan tanpa ledger tidak diterima. Pelajaran hunter X (riset 27 Des 2026, pola ditulis ulang): jangan lempar seluruh wildcard scope ke satu run agent — kelompokkan 3–5 host terkait per run dan ukur checks per host, bukan cuma findings (@mdp_sec); subdomain enumeration jangan percaya satu resolver, beri skor confidence per host dan uji tool di lab wildcard/palsu sebelum recon (@TheShahzada); baca file JavaScript termasuk lazy-loaded chunks sebelum klik manual, endpoint fitur tersembunyi tetap terlihat di JS (@zack0x01_); access control: uji identifier dari request vs session dan aksi sekunder export/download yang sering lupa cek otorisasi (@mihad0x1); temuan dirantai sampai dampak penuh, jangan berhenti di injection point (@__nav1n_); statistik laporan per kelas bug + status triage dicatat agar signature kelas terkuat terbaca (@Bicktivism); benchmark harness terhadap ground truth, coverage metrik utama, ledger per item wajib verdict (@auditorweb3). Jalur subdomain enumeration masing-masing tool dijalankan terpisah lalu digabung dan didedupe, karena beda tool beda hasil: subfinder (pasif cepat), amass (pasif+aktif dalam), subzada (49 sumber pasif + bukti DNS + prioritas target, terpasang ~/.local/bin/subzada dari github.com/theshahzada/subzada MIT; mode --passive untuk tanpa sentuh target, --probe/--active hanya scope yang mengizinkan). Keluaran satu tool boleh diverifikasi tool lain (subfinder | subzada check). Bahan belajar hunter lain dicatat: video AI bug hunting 5 fase @amahrous79, writeup business logic @mihad0x1, HuntDeck @mdp_sec. Setiap hunt memperbarui dua ruang pasangan pada giliran yang sama — Coverage Galian per Program (persentase galian, checklist tahap, vonis, permukaan belum disentuh) dan Portofolio Bug Bounty (status program) — hunt belum selesai dilaporkan sebelum keduanya sinkron.

### Checklist metode per program (mengikat, semua fase)
Setiap hunt wajib punya checklist metode berupa **subset relevan
terpilih skor permukaan, maks ±40 metode**, dipilih dari peta scope
Untuk membuat daftar dari file metode lokal, jalankan
`python3 scripts/hunt.py checklist <methods.txt> --maks 40
--kata oracle,vault` dari folder `hunt-methodology`; simpan hasilnya
di workspace hunt, bukan di paket skill. Skrip ini hanya memberi
peringkat kata kunci, bukan memilih atau memvalidasi kelas secara
otomatis. Sisanya
berstatus **tidak dipilih**dengan alasan satu baris — bukan vonis
bersih/tidak berdampak, dan tetap bisa dipakai bila permukaan
target cocok; metode lemah/tidak terpilih bukan jalur utama.
Targetnya 100% permukaan bernilai, bukan 100% metode. Tiap metode
terpilih berstatus eksplisit: **dicoba**(wajib bukti artefak:
log tool/fork, diff saldo, respons, atau angka terurai dari
berkas — boolean ketikan dan membaca kode saja bukan dicoba),
**belum dicoba**, atau **tidak relevan**(alasan tertulis yang
bisa diperiksa). Vonis nol hanya berlaku untuk metode yang
benar-benar dicoba; laporan hunt menyebut hitungan
dicoba/belum/tidak relevan/tidak dipilih apa adanya, ditampilkan
per program di ruang Coverage Galian per Program.

## Reading a codebase fast — solo auditor systems


### Pashov: docs-first, then literally line-by-line (P)
- His stated process is deliberately simple: read **all documentation thoroughly first**,
  then read the code **line by line — "each line, each character, and even each empty
  space"**; whenever something is not understood, go back to the docs/resources before
  moving forward. No tooling shortcut substitutes for this pass. [ETHSofia interview with
  Krum Pashov, Jul 2024 — ethsophia.com/blog/krum-pashov]
- Career path he prescribes (and took): master Solidity → read published contest/firm
  audit reports to learn bug classes → enter permissionless contests for paid practice →
  solo clients follow contest wins. He sustained 12h+ days for over a year to get there.
  [Same interview]

### Pashov's codified SOP: multi-lens passes over one full read (P/S)
His published `pashov/skills` solidity-auditor encodes his method as named review lenses
(distilled verbatim in the nur-cli SCA skill, which credits pashov/skills as its source):
- **Pass 0 — Discover + scope:** enumerate in-scope files; **exclude tests, mocks,
  interfaces, libs**; note entry points. [RoutineHub SCA skill, distilled from
  pashov/skills; pashov SKILL.md mode-selection, claudeskills.info]
- **Deploy scripts stay IN scope** — "a deploy script sets constructor arguments, hands
  over ownership and seeds state, and it carries real bugs. Excluding a dependency is an
  argument about code you did not write; a deploy script is code you did write."
  [pashov/skills SKILL.md, via claudeskills.info]
- **Lens 1 — Math precision:** rounding direction, precision loss, mulDiv edges, scaling
  mismatches, share/rate math.
- **Lens 2 — Access control:** every state-changer's caller assumption; missing or
  tautological guards; init paths; role graphs.
- **Lens 3 — Economic security:** value flows vs incentives; extractable combinations;
  fee/reward accounting; oracle-priced actions.
- **Lens 4 — Execution trace:** real call sequences end-to-end; state deltas per step;
  check-then-effect ordering.
- **Lens 5 — Invariant:** define what must always be true, then find **every write site
  that could break it** ("guard-lifting") — audit the writers, not just the invariant.
- **Lens 6 — Periphery:** integration edges — tokens, oracles, routers, receivers,
  callbacks — "the code you did not write."
- **Lens 7 — First principles**, **Lens 8 — Asymmetry** (who can cause harm vs who bears
  it; privilege/impact imbalance; grief asymmetries), **Lens 9 — Boundary** (zero, max,
  first, last, empty states).
- Plus three **gap-hunter seam lenses** aimed at the joins between passes, and mental
  tools: Feynman (explain it simply or you don't understand it), Socratic questioning,
  Inversion (assume the exploit exists; work backwards).
- **Finding-vs-lead discipline:** a lead is promoted to a finding only through hard
  judging gates — four-gate severity judging with confidence scoring, a dedup gate, and
  a completeness gate — and there are explicit **safe-pattern / do-not-report lists** so
  known-safe shapes are never written up. [RoutineHub SCA skill description, distilled
  from pashov/skills + PlamenTSV methodology]
- His solo reports show the output shape this produces: findings classed C/H/M/L/QA with
  an Impact × Likelihood risk matrix per finding. [Pashov Audit Group solo reports,
  github.com/pashov/audits — Hypercerts & Bear Cave reviews, 2023]

### Trust (Or Cyngiser): hunt the intent↔code divergence (P)
Three-step process behind his #1 streak:
1. **Understand the EVM and the industry** conceptually first (Solidity docs, DeFi
   concepts, common bug classes like reentrancy).
2. **Understand what the project is supposed to do** — conceptually, before code: for a
   staking contract, know how collateral-holding and withdrawal designs *should* work.
3. **Find where the code doesn't match the intent.** "Most of the time, the
   high-vulnerability bugs just come from an issue transcribing an idea into code." Then
   verify line-by-line against the documentation. Tooling: Foundry/Hardhat/Tenderly.
   [Patrick Collins interview with Trust, Medium, Jan 2023]

### Two-pass reading with `@audit` bookmarks (P, practitioner)
- Pass 1: skim-verify everything, dropping **`// @audit` checkpoint comments** wherever
  logic smells; prioritise by **lines of code × fund-handling** (largest contracts that
  handle funds, access control, upgradeability carry the most bugs), and **do library
  functions early** — self-contained but often critical.
- Pass 2: return to every bookmark, actually verify the suspicion, and only then write
  the report. Keep a **personal common-vulnerabilities checklist** and re-run it against
  the codebase whenever stuck. Check contest Discord at most once a day (sponsors/wardens
  leak focus areas there) — more is a distraction. [tonis.dev, "How to find critical bugs
  in Code4rena contests" — a warden's own process post]

### Corroboration from firm practice (S)
Trail of Bits' Nicolas Donboly teaches the same skeleton: (1) build a mental model from
the blueprints before hunting, (2) think like an attacker at edge cases and unforeseen
interactions, (3) write down **invariants — what should always be true — and fuzz them**
(Echidna/Medusa) to surface what manual review misses. [Trail of Bits blog, EthCC[8] talk
summary, Jul 2025]

### Note-taking / memory systems that scale
- **Personal vuln knowledge base:** one competitive auditor indexes the entire Solodit
  findings corpus locally (24 topic categories — lending, AMM, oracle, vault, liquidation,
  ERC-4626, donation inflation…) into a searchable vector DB, because "the problem isn't
  finding vulnerabilities, it's remembering them": auditing a new lending protocol means
  instantly recalling every historical lending finding class. [yoursAudit, Medium, 2026]
- The low-tech equivalent used by most wardens: the `@audit` bookmark file + a personal
  checklist that grows by one entry per contest judged. [tonis.dev]

---

## First-hunt bug patterns by codebase type


What these hunters check *first*, in order, per protocol type:

### Lending
1. **Share/index accounting asymmetries** — supply vs withdraw rounding, borrow index vs
   supply index drift, first-depositor + donation inflation of the exchange rate
   (Solodit: 265 ERC-4626 findings, 169 of them High/Medium; donation/share-price
   manipulation is the single most critical vault class). [Cyfrin/Solodit ERC-4626
   research synthesis; Pashov math-precision lens]
2. **Asymmetric validation across sibling paths** — one order/action type validated, its
   sibling not (the Injective Critical: limit orders ownership-checked, market orders in
   the same message not checked at all → any account drainable). Generalises: compare
   every parallel code path for the check that exists in one and not the other.
   [Injective researcher disclosure package, DeepWiki]
3. **Edge-triggered side effects in token wrappers** — the Hydration Critical lived in an
   aToken *transfer* function: a dust-below-existential-deposit remainder triggered an
   automatic withdraw-all on the recipient's behalf, minting excess stablepool shares.
   Hunt: transfer hooks, auto-withdraw/rebase triggers, "helpful" clean-up branches.
   [Hydration post-mortem]
4. Liquidation boundary conditions: partial liquidation leaving dust debt, health-factor
   rounding at exactly 1.0, collateral factor changes between check and seize (execution-
   trace + boundary lenses). [Pashov lenses 4 & 9]

### DEX / AMM
1. **Price derived from live balances** — Solodit checklist SOL-AM-PMA-1: "Is the price
   calculated by the ratio of token balances?" If yes, flash loans/donations manipulate
   it in one transaction. Price manipulation was the #2 loss vector of 2024: $52M across
   37 incidents. [Cyfrin, Solodit Checklist Explained: Price Manipulation]
2. **One-sided / unbalanced liquidity adds** — Raydium cp-swap: deposit validated so
   loosely that single-sided deposits minted LP and drained the other side. Check every
   deposit/mint path for amount validation on *both* legs. [Immunefi research blog]
3. **Partial-fill and residual handling in aggregator wrappers** — ignored `spentAmount`,
   unrefunded residuals, leftover allowances to routers. [Immunefi report #52923]
4. Swap invariant at boundaries: zero-liquidity pools, first swap, fee-on-transfer and
   rebasing tokens through the standard path. [Pashov boundary + periphery lenses]

### Oracles
1. Staleness/heartbeat checks missing on one feed of a multi-feed system; fallback feed
   with weaker validation than the primary (periphery lens: the integration edge is "the
   code you did not write" — but *your* validation of it is in scope). [Pashov lens 6]
2. Price-from-pool-reserves anywhere (see SOL-AM-PMA-1 above); TWAP windows short enough
   to move with a flash loan; ERC-4626 internal exchange rate used as the price source —
   vault price inflation is *permanent* (no arbitrageur corrects it), which is why CREAM
   lost ~$130M. [Cyfrin/Solodit ERC-4626 synthesis]
3. Decimal/scaling mismatches between feed and consumer (math-precision lens). [Pashov]

### Vaults / ERC-4626
1. **Inflation attack surface first:** empty or low-liquidity vault, first deposit,
   donation before/after deposit, virtual-shares/decimals-offset configuration.
   [Solodit ERC-4626 corpus — 55% of implementations in the analysed set had serious
   issues; empty/low-liquidity vaults "extremely vulnerable"]
2. `totalAssets()` that reads raw `balanceOf` (donation-manipulable) vs internal
   accounting; strategy adapters whose reported value can be inflated.
3. Vault tokens used as lending collateral priced by internal exchange rate (the Venus
   pattern). [Same synthesis]

### Cross-cutting (every codebase, first hour)
- **Spec-vs-code divergence list** — every documented behaviour the code implements
  differently (Trust's step 3; the single richest High source in contest post-mortems).
- **Every write site of each core invariant** (Pashov's guard-lifting): pick the 2–3
  invariants that keep the protocol solvent, grep every writer, audit the writers.
- **Sibling-path diffing:** for each validated path, find its unvalidated twin
  (Injective pattern).
- **Residuals & allowances:** anywhere a contract approves, pulls, or forwards funds —
  what is left behind on partial execution? (Report #52923 pattern.)
- **Boundary sweep:** first user, last user, zero amount, max amount, empty pool, paused
  state, just-upgraded state. [Pashov lens 9]

---

## Checklists, invariant guides, "how we audit X"


- **Zellic's four review classes (report §2.2, Zellic/publications)** — a ready-made review checklist:
  1. *Basic coding mistakes* — sieve with automated tools first; cursory familiarization read.
  2. *Business logic errors* — check code implements the spec; **also audit the spec/design itself** for inconsistencies and abuse cases (flawed tokenomics, share pricing, arbitrage opportunities).
  3. *Complex integration risks* — enumerate every external interaction and its ecosystem risks: flash loans, oracle manipulation, MEV/sandwich.
  4. *Code maturity* — general improvement/robustness pass.
- **Zellic per-function threat modelling (reports, "Threat Model" section)**: for critical functions, document **each externally controllable input** with three fields: *Control* (who controls it, e.g. "fully controlled by the caller"), *Constraints* (validation applied), *Impact* (what the input can affect). Absence of a model for a function is explicitly not a safety claim. This is a concrete, copyable threat-modelling format.
- **Trail of Bits invariant practice (Aave v4 + Telcoin reports, trailofbits/publications)**: engagements produce an explicit invariant list as a deliverable — *global system invariants* plus *per-function functional invariants* — then a "Summary of Failed Invariants" section; appendices teach the client to keep invariant fuzzing (Echidna/Medusa/Trident) running in CI. Telcoin report recommends: define invariants, fuzz them with a stateful fuzzer to find breaking instruction sequences, gate CI on them. ToB also runs **mutation testing** as a test-suite-quality check (appendix in Aave v4 report) and ships custom Slither detectors (e.g. access-control misconfiguration script) as appendices.
- **Trail of Bits — "Building secure Uniswap v4 hooks" (blog.trailofbits.com)**: distils dozens of hook audits into 7 recurring failure patterns (missing caller checks, unvalidated PoolKey trust, custom accounting leaks, wrong-hook timing, permission-bit mismatches, callback DoS, cross-callback state changes) and three accounting invariants to test for any value-moving hook: (1) no user receives output the accounting didn't charge for; (2) a same-transaction round trip cannot create value from accounting alone; (3) internal accounting must reconcile with real balances. Pattern: after enough engagements in a vertical, publish the recurring-failure checklist + the invariants.
- **Sigma Prime — audit page**: pre-declared property list as review driver ("balances reconcile, shares cannot be inflated, roles cannot be bypassed, exits remain available, upgrades cannot corrupt state"); deployment reality is in scope (deployment scripts/config reviewed against the threat model); remediation checked against the *original threat model*, not just the patch.
- **OpenZeppelin — audit blog post**: recurring-vuln checklist from 700+ audits: reentrancy (incl. read-only reentrancy), integer overflow/underflow in custom math, access-control misconfiguration, oracle manipulation/MEV, unprotected external calls to user-supplied addresses, missing input validation, business-rule errors. Plus the **audit-readiness kit** idea: before starting, list missing tests/docs the client must fix so audit time goes to deep issues.
- **ChainSecurity**: formal verification applied to critical invariants (esp. lending-market arithmetic and governance logic) alongside manual review; Securify-style compliance/violation property checking is their heritage (ETH Zürich spin-off).

---
