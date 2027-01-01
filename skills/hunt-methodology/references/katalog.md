# Katalog Kelas Bug — indeks

Kelas per arena hidup di berkas arenanya: ../../web3-audit/SKILL.md, ../../web-api-audit/SKILL.md, ../../infra-audit/SKILL.md, ../../app-audit/SKILL.md, ../../ai-audit/SKILL.md, ../../report-writing/SKILL.md.


---

<!-- Indeks kelas repo ini; rincian uji berada pada referensi arena. -->
# Katalog Bug — Acuan Utama Hunt per Kategori, Permukaan, dan Kelas

Katalog ini memetakan bug yang biasa ditemukan di program bug bounty
menurut **kategori target → permukaan serangan → kelas bug**, lengkap
dengan bentuk umumnya, kisaran severity, bukti minimum yang membuat
laporannya kuat, dan format laporannya. Tujuannya: menjadi acuan
utama saat memilih apa yang diuji pada sebuah target, dan indeks
belajar ke laporan-laporan disclosed yang terbukti dibayar.

Dibangun 4 Des 2026 dari tiga sumber: (1) korpus **bugbounty.wiki**
(91 ribu+ laporan disclosed; 30 kelas dengan jumlah laporan, median,
dan bounty tertinggi per kelas — angka per 4 Des 2026), (2) ideasi
API berbayar (GPT-6.2-Sol) untuk taksonomi dan anatomi laporan, dan
(3) pengalaman hunt kami sendiri (hunt-methodology + referensi Web2 dan
Aplikasi). Angka dan klaim korpus perlu diverifikasi ulang terhadap sumber
primer sebelum dipakai sebagai dasar keputusan.

## Cara memakai katalog ini (aturan pakai)

1. **Checklist dibangun dari model target, bukan dari seluruh
   katalog.**Petakan dulu aset bernilai, aktor, batas kepercayaan,
   dan siklus hidup target (tahap alur kita hunt-methodology), lalu pilih
   5–8 kelas yang masuk akal dari berkas permukaan yang relevan.
   Katalog penuh adalah peta, bukan daftar centang wajib.
2. **Status dicatat per hipotesis, bukan per kelas.**Pakai status:
   `tidak relevan` · `belum ditinjau` · `kontrol terkonfirmasi` ·
   `anomali` · `temuan terbukti`. "BOLA diperiksa" tidak berarti apa
   pun tanpa objek, role, dan transisi yang dicakup.
3. **Satu entri kanonis per kelas.**Permukaan primer sebuah kelas
   ditentukan oleh **tempat kontrol seharusnya ditegakkan**, bukan
   tempat gejala terlihat. Contoh: aplikasi Android menampilkan data
   akun lain karena API tidak memeriksa kepemilikan → kelas primernya
   BOLA di Web/API, bukan penyimpanan lokal Android. Kelas yang sama
   ditautkan silang dari permukaan lain, tidak diduplikasi.
4. **Akar masalah dan dampak adalah field terpisah.**RCE, account
   takeover, dan info disclosure sering adalah *dampak*; akar
   masalahnya deserialisasi, otorisasi hilang, atau kebocoran cache.
   Saat mencatat lead, tulis keduanya — ini juga sidik jari untuk
   cek duplikat (Gate 8/8X).
5. **Pisahkan putaran cakupan dari putaran kedalaman.**Setelah
   pemetaan, pilih 2–3 batas bernilai tertinggi dan telusuri sampai
   state akhir (accounting sepanjang siklus hidup posisi, izin
   sesudah perubahan identitas, otorisasi job sesudah role dicabut).
   Kegagalan utama berburu berbekal checklist: menganggap "semua
   permukaan disentuh" sama dengan "semua kontrol penting dievaluasi".
6. **Angka korpus adalah sinyal, bukan estimasi peluang.**Volume
   laporan memory corruption (25 ribu) tidak membuatnya prioritas di
   atas accounting Web3 untuk profil kami. Tren yang naik (kontrak
   pintar ×4,1 pangsa laporan terbaru; DOM XSS; deserialisasi tak
   aman; XXE; SQL injection) berguna sebagai pengingat cakupan.
7. **Nomor kelas bersifat append-only.**Kelas baru selalu mendapat
   nomor berikutnya (kelas 39 dst.) dan tidak pernah mengubah nomor
   lama, agar rujukan dari dossier, lead register, dan skill tidak
   pernah rusak. Subentri memakai huruf (21A/21B).

Setiap entri kelas di berkas 01–05 memuat, selain bentuk umum,
severity, dan bukti minimum: **alur uji**(langkah kerja per kelas),
**tool**(dari toolchain yang benar-benar terpasang — lihat daftar
di ../SKILL.md `hunt`), dan **contoh nyata**dari laporan
disclosed bugbounty.wiki (halaman kelas dibaca 4 Des 2026;
pengembangan katalog pada tanggal yang sama menambah kelas 39
prototype pollution sebagai entri tersendiri, memisah 21A
deserialisasi dari 21B XXE, dan melengkapi clickjacking/open
redirect di kelas 19).

Pengembangan putaran kelima (8 Des 2026) menambah sudut kedua di
setiap kelas: **Pola pertahanan (sudut auditor)**— bagaimana
program seharusnya melindungi diri dari serangan kelas itu, dalam
tiga lapis: kontrol pencegahan utama yang konkret per mekanisme
kelas (bukan nasihat generik), lapisan pendukung berupa deteksi,
pencatatan, dan pembatasan dampak bila pencegahan lolos, dan
fokus pemeriksaannya: kontrol mana yang dibuktikan auditor ada
atau tidak ada di target. Bidang ini adalah sumber bagian
Rekomendasi pada laporan firma (Laporan hunt-methodology):
laporan kita ditulis dengan dua suara — hunter yang membuktikan
celahnya dan auditor profesional yang menunjukkan cara
menutupnya — dan rekomendasi generik tempelan halaman CWE
dilarang. Sumber sisi pertahanannya: OWASP Cheat Sheet Series
dan ASVS, bagian mitigasi SWC Registry, pola aman OpenZeppelin
dan Trail of Bits, kontrol OWASP MASVS, model The Update
Framework, dan bagian mitigasi OWASP LLM Top 10.

Pengembangan putaran keempat (8 Des 2026) menambah **peta jalur**
di setiap kelas: 178 jalur eksekusi utama diuraikan satu per satu,
dan setiap jalur memuat tiga hal — bagaimana jalur itu semestinya
dijalankan (langkah inti yang benar), pola masalah/bug yang sering
terjadi di jalur itu (dengan jumlah teknik hanya dari halaman
kelas wiki yang benar-benar dibaca), dan variasi uji yang bisa
dijalankan untuk menemukan celahnya (input yang divariasikan,
urutan/pengulangan yang dimainkan, sinyal yang diamati, kontrol
pembandingnya). Cara memakai katalog saat hunt: pilih kelas dari
target, baca model "seharusnya"-nya, lalu jalankan variasi uji per
jalur dari yang pola masalahnya terbanyak.

Pengembangan putaran ketiga (8 Des 2026) menambah dua bidang di
setiap kelas, ditambang dari halaman kelas bugbounty.wiki, repo
GitHub tepercaya per domain (SWC Registry, Trail of Bits
building-secure-contracts, PayloadsAllTheThings, HackTricks, OWASP
MASTG & LLM Top 10, riset PortSwigger, dokumentasi resmi
Chainlink/GitHub/Electron): **cara kerja seharusnya**— model
perilaku benar program/fitur itu (alur yang dimaksud, invarian dan
titik validasi yang ditegakkan implementasi yang benar), dan
**pola berhasil — yang dicari**— bentuk bug konkret yang terbukti
berulang kali menghasilkan laporan disclosed untuk kelas itu.
Pasangan ini adalah alat pemetaan hunt: pegang model "seharusnya",
lalu cari penyimpangannya persis di titik yang disebut pola
berhasilnya.

Pengembangan putaran kedua (4 Des 2026 malam) menambang 17 halaman
kelas wiki yang belum dibaca, panduan bugbounty.fyi/learn dan
/advanced, serta Hall of Fame Immunefi. Hasilnya: hampir setiap
kelas kini juga memuat **pola terbukti (korpus)**— kategori teknik
yang benar-benar menghasilkan laporan disclosed, lengkap dengan
jumlah laporannya (mis. korpus BAC: bypass login & autentikasi
2.284 teknik; korpus ATO: penautan OAuth 169, manipulasi respons
OTP 140) — dan contoh bernama tambahan dari disclosure publik
(KuCoin–Zendesk, Homebrew–Jenkins, Autodesk Fusion 360, aplikasi
Capacitor, serta pembayaran Immunefi: Wormhole $10 jt, Aurora
$6 jt, Polygon ±$2,2 jt, Notional >$1 jt, Fei $800 rb, Port
Finance ±$630 rb, Redacted Cartel $560 rb, 88mph $42 rb).

## Peta berkas

| Berkas | Isi |
|---|---|
| [`../../web3-audit/SKILL.md`](../../web3-audit/SKILL.md) | Web3: kontrak/program inti (EVM + Solana), komposisi protokol & oracle, governance/upgrade, bridge, layanan off-chain protokol |
| [`../../web-api-audit/SKILL.md`](../../web-api-audit/SKILL.md) | Web & API: identitas/federasi/sesi, API & backend (REST/GraphQL/RPC/WebSocket/webhook/worker), frontend & batas kepercayaan browser |
| [`../../infra-audit/SKILL.md`](../../infra-audit/SKILL.md) | Edge/proxy/cache, domain/DNS/cloud & aset eksternal, CI/CD & rantai pasok |
| [`../../app-audit/SKILL.md`](../../app-audit/SKILL.md) | Aplikasi: Android/iOS, desktop native & Electron, ekstensi browser, wallet & klien signing |
| [`../../ai-audit/SKILL.md`](../../ai-audit/SKILL.md) | Fitur AI/LLM: otorisasi retrieval & tindakan agen, isolasi tenant, kebocoran data |
| [`../../report-writing/SKILL.md`](../../report-writing/SKILL.md) | Anatomi laporan yang kuat, penyesuaian per venue, template Bahasa Indonesia + Inggris, 5 penyebab downgrade/penutupan |

Pasangan di repo ini: metode hunt lengkap ada di
`../SKILL.md` (skill utama + 18 famili Web/API + detail aplikasi);
riset format per venue ada di `../../report-writing/SKILL.md`;
radar program ada di `../../program-radar/SKILL.md`. Katalog ini adalah
**indeks kelasnya**— checklist uji per famili tetap di referensi,
katalog menunjuk ke sana. Skill `hunt-methodology` merujuk katalog ini
secara eksplisit sebagai indeks kelas resmi di **Scope**
(penyusunan daftar hipotesis: pilih 5–8 kelas, catat nomor kelas +
status per hipotesis) dan **Uji dalam**(pemilihan hipotesis, putaran
cakupan vs kedalaman, pencatatan nomor kelas pada setiap lead).

## Indeks kelas global (statistik bugbounty.wiki, 4 Des 2026)

Jumlah = laporan disclosed di kelas itu; median/top hanya dari
laporan yang menampilkan bounty (banyak program men-disclose tanpa
angka — ini angka publik, bukan semua pembayaran).

| Kelas (wiki) | Laporan | Median | Top | Berkas kami |
|---|---|---|---|---|
| Memory corruption | 25.250 | $4.000 | $250k | 04 |
| Broken access control | 10.012 | $900 | $500k | 02 (juga 01, 04) |
| Smart contract vulnerabilities | 9.324 | —* | —* | 01 (dipecah 10 kelas) |
| Information disclosure | 7.258 | $560 | $100k | 03 (juga 02) |
| RCE | 6.984 | $2.000 | $250k | 02, 04 (sebagai dampak) |
| XSS | 6.603 | $900 | $101k | 02 |
| Denial of service | 3.979 | $625 | $15k | 01, 02 |
| Account takeover | 2.445 | $1.000 | $100k | 02 (sebagai dampak) |
| Business logic flaws | 2.380 | $1.500 | $30k | 02 (juga 01) |
| Path traversal & file inclusion | 2.186 | $1.500 | $112k | 02 |
| SQL injection | 1.921 | $1.500 | $30k | 02 |
| IDOR | 1.723 | $1.500 | $50k | 02 |
| Mobile app vulnerabilities | 1.492 | $1.500 | $14k | 04 |
| Race conditions | 1.417 | $2.000 | $31k | 02 (juga 01) |
| Security misconfiguration | 1.258 | $1.000 | $30k | 03 |
| CSRF | 1.246 | $500 | $30k | 02 |
| Cryptographic weaknesses | 1.200 | $750 | $13k | 02, 04 |
| SSRF | 1.181 | $1.500 | $42k | 02 |
| Open redirect | 867 | $300 | $10k | 02 |
| Clickjacking & UI spoofing | 807 | $1.000 | $13k | 02, 04 |
| Leaked secrets & credentials | 770 | $1.000 | $50k | 03 |
| Unrestricted file upload | 605 | $1.419 | $23k | 02 |
| Subdomain takeover | 492 | $500 | $10k | 03 |
| OAuth & SSO flaws | 474 | $2.100 | $55k | 02 |
| Request smuggling & header injection | 394 | $1.000 | $36k | 03 |
| XXE | 378 | $600 | $7.500 | 02 |
| CORS misconfiguration | 277 | $1.000 | $10k | 02 |
| Web cache poisoning & deception | 243 | $1.000 | $9.700 | 03 |
| AI & LLM vulnerabilities | 213 | $6.000† | $6.000† | 05 |
| Prototype pollution | 133 | $5.000 | $10k | 02 (kelas 39) |

\* Kelas kontrak pintar di wiki: median/top yang tampil ($1.000)
tidak representatif — sebagian besar laporan Web3 di sana tanpa angka
bounty publik. Untuk Web3 pakai tabel venue (Immunefi dkk.), bukan
angka wiki. Sebagai skala venue: Immunefi menyatakan telah membayar
>$140 jt ke peneliti di >650 protokol; median pembayaran Critical-nya
$20.000 dan temuan Critical menyerap 92,7% dari seluruh nilai bounty
yang dibayarkan (analisis Immunefi, Feb 2023) — konsentrasi nilai di
Critical jauh lebih ekstrem daripada yang disarankan tabel wiki.
† Kelas AI/LLM: sampel masih kecil (213 laporan), median
belum stabil.

Analisis celah terhadap 30 kelas wiki + tipe umum bugbounty.fyi
(diperiksa ulang 4 Des 2026): semua kelas wiki kini punya entri atau
subentri kanonis di katalog. Yang sebelumnya tipis dan kini
dilengkapi: prototype pollution (dulu hanya disebut di kelas 16 →
kelas 39 tersendiri), deserialisasi tak aman (dulu berbagi entri →
21A tersendiri; tekniknya sedang tren naik ×1,9), clickjacking & UI
spoofing serta open redirect (dulu hanya baris statistik → perlakuan
penuh di kelas 19). Tipe umum di bugbounty.fyi/learn (broken access
control, XSS, authentication flaws, SSRF, injection, business logic,
exposed secrets/misconfiguration) seluruhnya tercakup.

## Peta kelas dampak (wiki) → akar masalah (katalog)

Wiki mendaftarkan beberapa *dampak* sebagai kelas. Di katalog,
dampak dicatat terpisah dari akar masalah (aturan pakai no. 4);
peta ini menunjukkan akar masalah yang paling sering mengantar ke
dampak itu:

| Dampak | Akar masalah tersering di katalog |
|---|---|
| Account takeover (2.445 laporan, top $100k) | 11 BOLA pada update profil/reset · 13 federasi/token · 14 recovery & transisi identitas · 30 IPC (Telegram Desktop) · 35 WebView (rantai rewards) · 39→gadget otorisasi (jarang) |
| RCE (6.984 laporan, top $250k) | 16 injeksi command/template · 21A deserialisasi · 33 memory safety · 28 CI/CD (eksekusi build) · 34 updater |
| Information disclosure (7.258 laporan, top $100k) | 11 BOLA baca · 26 eksposur aset/secrets · 25 cache deception · 31 penyimpanan lokal aplikasi · 36 retrieval AI lintas tenant |
| Pencurian dana Web3 | 1 accounting · 2 kontrol akses · 3 oracle/pricing · 5 reentrancy/CPI · 8 bridge |

## Contoh laporan nyata untuk dipelajari

- **RCE**— write-up Google $90.000; GitHub Pages (beberapa RCE via
  konfigurasi Kramdown tidak aman) $25.000; KindleDrip (dari alamat
  email Kindle ke pemakaian kartu kredit korban) $18.000; Tailscale
  (DNS rebinding) $10.000.
- **Account takeover**— membuka kunci mobil merek besar dari jarak
  jauh (Nov 2026); Telegram Desktop: ATO satu klik via injeksi IPC;
  rantai 4 bug lewat WebView rewards → ATO penuh.
- Setiap halaman kelas di bugbounty.wiki adalah pelajaran: cara kerja
  kelasnya, apa yang dicoba hunter, dan laporan aslinya. Jadikan
  bahan belajar ahli sebelum menguji kelas itu di target baru — pola yang
  terbukti, bukan untuk menyalin laporan orang (lihat aturan
  anti-plagiarisme di skill `../../report-writing/SKILL.md`).
