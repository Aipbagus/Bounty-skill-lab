# Arena Aplikasi

Metodologi + katalog kelas aplikasi di **Uji dalam**: Android/iOS,
Electron, desktop native, ekstensi browser, wallet. Sisi klien di
sini; API backend di `../../web-api-audit/SKILL.md` via inventaris backend/paritas
dan famili 13/16 referensi Web2.

Research-first, pola ditulis ulang (tanpa menyalin teks/payload/
kode) dari OWASP MASTG (CC-BY-SA-4.0), skill `mastg`
ChiChou/grapefruit (MIT), Doyensec Electron Checklist, dan
kerangka wallet CertiK, dilengkapi rancangan alur analisis API
berbayar. Klaim dan prosedur harus diverifikasi terhadap dokumentasi
primer sebelum dipakai pada target.

Prioritas di Linux: **Android dan Electron dulu**. iOS/desktop
native dipetakan, tetapi review artefak di Linux bukan konfirmasi
perangkat. Korpus bugbounty.wiki (4 Des 2026): mobile 1.492
laporan, median $1.500, top $14k; memory corruption 25.250, median
$4.000, top $250k. Playbook lima bagian: loop inti, permukaan,
cek cepat, sering terlewat, routing (pola Cybermes, Apache-2.0).
Semua pola **pola**
sampai gerbang promosi Radar `../../hunt-methodology/SKILL.md` terpenuhi.


## Standar bukti

- **Tiga tingkat, jangan dicampur:**(1) *lead statis* dari
  dekompilasi/artefak; (2) *perilaku boundary teramati* pada
  perangkat/VM kita dengan akun uji kita; (3) *dampak
  terverifikasi* pada prinsipal/aset yang dilindungi. Hanya
  tingkat 3 boleh berlabel validasi Validasi (`poc_verified`/
  `replay_stable`); dekompilasi saja tidak pernah cukup.
- **Komponen terekspos bukan temuan.**Wajib dijawab: siapa
  mengendalikan inputnya, aksi/data terlindungi apa yang
  dipertaruhkan, kontrol apa yang absen/salah tempat. Tanpa
  ketiganya, tetap lead.
- **Anti-hype:**ketiadaan/kelemahan certificate pinning bukan
  temuan (kondisi uji, bukan pelanggaran); identifier klien yang
  bisa dibalik (API key publik per-desain) bukan "hardcoded
  secret" — yang dihitung nilai yang benar-benar mengotorisasi;
  cache/database yang hanya bisa dibaca aplikasi itu sendiri bukan
  kebocoran lintas-prinsipal; flag debug dan output scanner
  (termasuk MobSF) adalah lead sampai boundary terbukti.
- **Hanya perangkat, akun, artefak kita**(data canary).
  Instrumentasi/bypass proteksi (pinning, root/jailbreak detection)
  hanya pada build/perangkat kita dan bila aturan program tidak
  melarangnya — sebagian program melarang modifikasi biner, baca di
  Scope. Aplikasi tanpa program bounty: tanpa izin tertulis,
  riset pasif publik saja (kasus Tangent).
- **Impacts in Scope dan Gate 8/8X/9/10 berlaku:**tanpa baris impact
  yang membayar = lead; tracker/deprecation/versi beredar dicek
  sebelum paket disusun.


## Pipeline

**1. Scope & lingkungan.**Tetapkan tertulis sebelum menyentuh
artefak: build yang diizinkan (distribusi resmi program vs build
pemilik), versi minimum in-scope, perangkat/OS uji, akun uji
(peran/tenant), instrumentasi/modifikasi diizinkan atau tidak,
syarat bukti program (sering: rekaman layar dan/atau hash
perilaku di perangkat — catat formatnya agar tahap 5
mengumpulkannya sejak awal). Wallet: hanya key/dana uji yang bisa
dibuang, tidak pernah key berisi dana nyata, tidak pernah materi
pemulihan dalam bukti. *Routing:* scope terkunci → intake; web
pendamping → `../../web-api-audit/SKILL.md`.

**2. Intake & provenance.**Catat platform, versi/build, ID
paket/bundle, sumber perolehan (tautan resmi program/store/rilis
GitHub), status tanda tangan, dan **SHA-256 artefak**. Build yang
tidak bisa ditautkan ke rilis resmi tidak bisa dilaporkan. Versi
diuji dicatat berdampingan versi yang beredar saat laporan
ditulis; selisih dinyatakan terbuka (pasangan Gate 9/10).
*Routing:* terverifikasi → peta permukaan; provenance meragukan →
berhenti.

**3. Peta permukaan per platform**(boundary dulu):
- **Android:**titik masuk exported (activity/service/receiver/
  provider, App Links, skema kustom) — handler mengautentikasi aksi
  atau percaya pengirim?; WebView (navigasi, bridge JS, asal konten
  yang mencapai method berprivilese); siklus hidup data (log,
  allowBackup, notifikasi, clipboard, penyimpanan bersama) lintas
  logout/ganti akun; provenance tanda tangan + batas SDK pihak
  ketiga (SDK penerima token sesi mewarisi kepercayaan penuh);
  injeksi canary lab (ContentProvider
  selection/sortOrder, intent extra/deep-link, JS-bridge URL asing,
  query lokal/SQLCipher/log — berhenti pada penanda yang
  menyeberang batas). Tool: `jadx`, `apktool`/`apkanalyzer`,
  `apksigner`, `adb` + perangkat sendiri (`scrcpy` bila terpasang).
- **iOS:**Universal Links/skema kustom/ekstensi/share; state
  bersama (Keychain access group, App Groups, pasteboard, pratinjau
  notifikasi); navigasi `WKWebView` + handler pesan skrip (siapa
  boleh memanggil, data apa); pengecualian ATS, entitlement, tanda
  tangan. Di Linux `plistlib`/`llvm-objdump`; bukti runtime butuh
  iPhone nyata (Mac+Xcode untuk simulator), statis-only dilabeli
  begitu.
- **Electron: XSS dapat berdampak pada proses native**— periksa jembatan
  preload/IPC, konfigurasi renderer, asal konten, dan validasi pemanggil.
  dulu (Doyensec): inventaris `contextBridge`/kanal IPC dan titik
  validasi pengirim/frame/argumen; konten remote & integrasi
  (`openExternal`, protokol kustom, unduhan, akses file);
  konfigurasi (`nodeIntegration`, `contextIsolation`, sandbox,
  penimpaan verifikasi sertifikat, permission handler, versi) —
  register, bukan temuan otomatis; update (kanal, tanda tangan
  paket, rollback; pasangan famili 18 Web2). Tool:
  `@electron/asar`, `ripgrep`, DevTools, `strace`/Procmon.
- **Desktop native:**boundary privilese (service/helper
  terelevasi/IPC lokal — siapa memengaruhi inputnya); file &
  pemuatan (asosiasi, importer, plugin, deserialisasi format
  sendiri, jalur dependensi); spesifik platform (service+ACL
  Windows; entitlement/XPC/tanda tangan macOS; unit/socket
  Unix/paket Linux). Path permisif/peringatan parser = lead sampai
  menyentuh operasi berprivilese/data terlindungi. Belum ada sumber
  sekelas MASTG/Doyensec untuk platform ini — worksheet dari prinsip
  boundary Doyensec + teknik lapangan terverifikasi silang,
  kandidat termuda. Tool: `file`/`readelf`/`objdump`, Procmon+
  Sigcheck (VM Windows sendiri), `codesign`/`otool`. Ghidra sengaja
  tidak dipasang (RAM VM).
- **Wallet:**ikuti kunci/datanya dulu (CertiK), checklist platform
  sesudahnya: pembangkitan seed/kunci (entropi, derivasi);
  penyimpanan (Keychain/Keystore, atribut akses, persistensi
  sesudah uninstall, backup cloud); node/RPC tepercaya bawaan siapa
  dan node jahat bisa apa (saldo palsu, sensor, arahkan tanda
  tangan); **permintaan → tampilan → tanda tangan**mengikat origin,
  chain, akun, penerima, maksud — selisih tampil vs ditandatangani
  adalah kelas utama; sesi koneksi (izin WalletConnect/provider,
  ganti chain/akun, disconnect, persetujuan basi); kebocoran (log,
  clipboard, snapshot latar, notifikasi, data ke server terpusat).
  Tool: DevTools ekstensi, tool platform, Anvil + key buang.

*Routing:* terpetakan → register; backend terlihat → inventaris
backend + `../../web-api-audit/SKILL.md`.

**4. Register komponen statis**— register, bukan daftar temuan.
Satu baris per komponen: lokasi → **input → pemanggil → penegak
kontrol → aksi/data dilindungi → status review**. Masuk: titik
masuk, jembatan renderer/IPC/WebView, penyimpanan, helper
berprivilese, updater, klien API (host/versi/autentikasi). Petakan
tiap area ke kontrol MASVS + test case MASTG agar lubang cakupan
terlihat. MobSF untuk inventaris saja, keluarannya tidak pernah
dikutip sebagai temuan. Tool: `jadx`, `apktool`, `@electron/asar`,
`ripgrep`. *Routing:* komponen rentan → observasi runtime, bukan
klaim versi.

**5. Observasi runtime & bukti.**Perangkat/VM sendiri, dua akun
uji bila diizinkan, penanda sintetis; amati tiap transisi: masuk →
ganti akun → aksi sensitif → keluar → pemulihan/pencabutan. Jalur
normal dulu (`adb logcat`, `strace`/Procmon, DevTools, log
aplikasi); instrumentasi Frida/Objection (pola `mastg` Grapefruit:
audit terstruktur aplikasi berjalan, bukti runtime + ID test
OWASP) hanya eskalasi bila observasi normal tak memutuskan, pada
build/perangkat kita sesuai tahap 1. **Paket bukti:**versi/build +
SHA-256, OS/perangkat, peran akun, aturan yang diharapkan,
perilaku teramati, pembersihan. Rekaman yang dituntut program: satu
rekaman pendek — status akun awal, aksi/transisi diuji, status
keamanan hasil — plus log/trace teredaksi atau referensi register;
redaksi saat perekaman, bukan sesudahnya. Pacing/berhenti-di-429
Web2 berlaku penuh. *Routing:* terbukti → kualifikasi; trafik
backend → inventaris.

**6. Inventaris backend & paritas.**Tiap endpoint diikat ke fitur:
metode, templat rute, versi API, autentikasi, konteks tenant, aksi
UI pemicu (artefak statis + trafik alur resmi via DevTools/
`mitmproxy` bila intersepsi diizinkan). Endpoint khusus aplikasi =
inventaris, bukan kerentanan; naik kelas hanya bila kontrol server
terbukti hilang/tidak konsisten. Paritas: famili 13 Web2 (operasi
kanonis sama di web/aplikasi/versi lama), asinkron famili 16 (hasil
job/ekspor hidup lebih lama dari keanggotaan). Backend sama sering
menegakkan otorisasi beda mobile vs web — nilai dengan kelas
berkas 02, laporkan sebagai temuan API bila kontrol gagal di
server. Tiga rangkai tersering membayar: token aplikasi diterima
web tanpa cek audience; operasi disembunyikan UI web diterima API
klien aplikasi; otorisasi ditegakkan di klien sehingga request
mentah lolos dari konteks mana pun. *Routing:* delta paritas →
famili Web2 1/13; API murni → `../../web-api-audit/SKILL.md`.

**7. Kualifikasi & serah-terima.**Kandidat keluar dengan enam hal:
prinsipal terdampak, aset dilindungi, kontrol yang gagal (+ di
komponen mana seharusnya), konsekuensi teramati, tingkat bukti,
status pembersihan. Lalu gerbang Validasi (Gate 8/8X/9/10; kelas
kehilangan dana — biasanya tidak langsung/tidak ada, apa adanya),
format Laporan via `../../report-writing/SKILL.md`, kirim oleh operator sendiri Tutup ronde.
Statis-saja ditahan sebagai lead + catatan konfirmasi pemilik apa
yang menaikkannya. **Akuntansi ber-ID (MASTG v2):**kontrol (MASVS)
→ kelemahan (MASWE/kelas 30–35) → tes (MASTG); cakupan dari ID tes
yang dieksekusi, catatan tes: Overview, Steps, Observation,
Evaluation. Pass pertama: satu aplikasi Android/Electron berbagi
API dengan web, satu operasi sensitif lintas klien + satu transisi
identitas — register + paritas + paket bukti rapi = metodologi
berulang, temuan atau bukan.

## Scope & lingkungan uji


Tetapkan tertulis sebelum menyentuh artefak: build yang diizinkan
(sumber distribusi resmi program vs build yang disediakan pemilik),
versi/build minimum yang in-scope, perangkat dan OS uji, akun uji
(peran dan tenant), apakah instrumentasi/modifikasi build diizinkan
aturan program, dan syarat bukti program (banyak program aplikasi
menuntut rekaman layar dan/atau hash transaksi/perilaku di perangkat —
catat formatnya di sini agar Seksi 5 mengumpulkannya sejak awal).
Untuk wallet: hanya key dan dana uji yang bisa dibuang; tidak pernah
key berisi dana nyata, tidak pernah menampilkan materi pemulihan dalam
bukti apa pun.

**Routing berikutnya:** scope terkunci → intake artefak (2); permukaan web pendamping → WEB2-ANNEX.

## Intake artefak & provenance


Setiap artefak yang masuk dicatat sebelum dianalisis: platform, nomor
versi/build, ID paket/bundle, sumber perolehan (tautan resmi program,
store, rilis GitHub proyek), status tanda tangan (penandatangan,
validitas), dan **SHA-256 artefaknya**. Provenance adalah bagian dari
bukti: temuan pada build yang tidak bisa ditautkan ke rilis resmi
target tidak bisa dilaporkan. Versi yang diuji selalu dicatat berdampingan
dengan versi yang beredar saat laporan ditulis; bila berbeda, selisihnya
dinyatakan terbuka (pasangan Gate 9 untuk jalur aplikasi).

**Routing berikutnya:** artefak terverifikasi → peta permukaan (3); provenance meragukan → berhenti, jangan uji biner tak jelas asal.

## Peta permukaan per platform


Satu worksheet per platform; urutan di dalam worksheet adalah urutan
nilai — boundary dulu, baru bug per komponen.

### Android
1. **Titik masuk:** activity/service/receiver/provider yang exported,
   App Links, dan skema kustom — sesudah routing, apakah handler
   mengautentikasi aksi yang diminta, atau percaya begitu saja pada
   pengirim intent/deeplink?
2. **WebView:** kebijakan navigasi (domain apa yang boleh dimuat),
   eksposur bridge JavaScript ke konten yang bisa dipengaruhi pihak
   lain, dan asal konten yang bisa mencapai method berprivilese.
3. **Siklus hidup data:** token dan data sensitif di log, backup
   (allowBackup), notifikasi, clipboard, dan penyimpanan bersama —
   diperiksa lintas logout dan pergantian akun, bukan hanya saat login.
4. **Kepercayaan rilis:** provenance tanda tangan dan batas SDK pihak
   ketiga (SDK yang menerima token sesi mewarisi kepercayaan penuh).
5. **Injeksi canary (lab P-050 s.d. P-053):** ContentProvider
   selection/sortOrder, intent extra/deep-link parameter, WebView
   JS-bridge via URL asing, query lokal/SQLCipher/log — data dan
   perangkat uji sendiri, berhenti pada penanda yang menyeberang
   batas.
Tool pertama: `jadx` (kode + call site), `apktool`/`apkanalyzer`
(manifest + resource), `apksigner` (identitas artefak), `adb` +
emulator/perangkat sendiri + `scrcpy` (observasi + rekaman).

### iOS
1. **Titik masuk:** Universal Links, skema URL kustom, ekstensi dan
   alur share — klaim domain dan penanganan parameter masuk.
2. **State bersama:** access group Keychain, App Groups, pasteboard,
   dan pratinjau notifikasi sebagai permukaan lintas-aplikasi.
3. **Konten web:** navigasi `WKWebView` dan handler pesan skrip —
   siapa boleh memanggil handler native dan dengan data apa.
4. **Transport & distribusi:** pengecualian ATS, entitlement, dan
   tanda tangan sebagai konteks kepercayaan.
Di Linux: inspeksi artefak dengan `plistlib`, `llvm-objdump`, Ghidra.
Bukti runtime menuntut iPhone nyata (Mac + Xcode untuk simulator dan
inspeksi lebih dalam); observasi statis-only dilabeli persis begitu.

### Electron
Model ancamannya satu kalimat: **di Electron, XSS biasa berdampak
RCE** — maka yang diperiksa pertama adalah jembatannya, bukan
halamannya (pola Doyensec).
1. **Renderer → preload → main:** inventarisasi API `contextBridge`
   dan setiap kanal IPC; di titik mana pengirim, frame asal, dan
   argumen divalidasi — dan di titik mana tidak.
2. **Konten remote & integrasi desktop:** kebijakan navigasi dan
   jendela baru, `openExternal`, handler protokol kustom, unduhan,
   dan akses file dari konten yang bisa dipengaruhi penyerang.
3. **Konfigurasi jembatan:** `nodeIntegration`, `contextIsolation`,
   sandbox, penimpaan verifikasi sertifikat, permission handler,
   versi Electron — sebagai register konfigurasi, bukan daftar temuan
   otomatis.
4. **Update:** kanal rilis, verifikasi tanda tangan paket update, dan
   kebijakan rollback (rantai kepercayaan rilis, pasangan famili 18
   annex Web2).
Tool pertama: `@electron/asar` untuk artefak terpaket, `ripgrep`
untuk call site preload/IPC, DevTools bila tersedia, `strace` (Linux)
/ Procmon (Windows) untuk observasi runtime normal.

### Desktop native (Windows/macOS/Linux)
1. **Boundary privilese:** service, helper terelevasi, IPC lokal —
   petakan siapa bisa memengaruhi input proses berprivilese itu.
2. **File & pemuatan:** asosiasi file, importer proyek, plugin,
   deserialisasi format milik sendiri, dan jalur pencarian dependensi.
3. **Spesifik platform:** identitas service + ACL (Windows);
   entitlement, helper XPC, tanda tangan (macOS); unit service,
   socket Unix, kepercayaan paket (Linux).
Peringatan disiplin: path permisif atau peringatan parser adalah lead
sampai terbukti menyentuh operasi berprivilese atau data terlindungi.
Catatan kejujuran cakupan: untuk platform ini tidak ada sumber
metodologi terverifikasi sekelas MASTG/Doyensec — worksheet ini
disusun dari prinsip boundary Doyensec + teknik lapangan selektif
yang diverifikasi silang, dan statusnya kandidat paling muda di annex
ini. Tool pertama: Ghidra; `file`/`readelf`/`objdump` di Linux;
Procmon + Sigcheck di VM Windows milik sendiri; `codesign`/`otool`
di macOS.

### Aplikasi wallet (mobile, ekstensi, desktop)
Ikuti kunci dan datanya (kerangka pertanyaan CertiK), dalam urutan
ini — checklist per platform datang sesudahnya, bukan sebelumnya:
1. Bagaimana seed/kunci dibangkitkan (entropi, standar derivasi)?
2. Disimpan di mana dan bagaimana (Keychain/Keystore, atribut akses,
   persistensi sesudah uninstall, backup cloud)?
3. Node/RPC yang dihubungi tepercaya atau bawaan siapa — dan node
   kustom jahat bisa melakukan apa (menampilkan saldo palsu, menyensor,
   mengarahkan tanda tangan)?
4. **Permintaan → tampilan → tanda tangan:** apakah layar persetujuan
   mengikat origin peminta, chain, akun, penerima, dan maksud
   transaksi/pesan secara jelas — selisih antara yang ditampilkan dan
   yang ditandatangani adalah kelas utama wallet.
5. Sesi koneksi: izin WalletConnect/provider terinjeksi, pergantian
   chain/akun, disconnect, dan persetujuan basi yang bertahan.
6. Kebocoran permukaan: seed/kunci di log, clipboard, screenshot/
   snapshot latar, pratinjau notifikasi; data apa yang dikirim ke
   server terpusat dan bagaimana server menyimpannya.
Tool pertama: DevTools ekstensi browser, tool platform di atas, dan
chain lokal (Anvil) dengan key buang — bukti perilaku persetujuan
direkam tanpa pernah menampilkan materi pemulihan.

**Routing berikutnya:** permukaan terpetakan → register komponen (4); backend terlihat → inventaris backend (6) + `web-api.md`.

## Register komponen statis


Pass statis menghasilkan **register**, bukan daftar temuan. Untuk
setiap komponen catat satu baris: lokasi di artefak → **input → siapa
pemanggilnya → komponen yang menegakkan kontrol → aksi/data yang
dilindungi → status review**. Yang masuk register: titik masuk
platform (Seksi 3), jembatan renderer/IPC/WebView, lokasi penyimpanan
(token, database, preferensi, file), helper berprivilese, konfigurasi
updater, dan klien API (host, versi, mekanisme autentikasi). Pola
MASTG dipakai sebagai peta cakupan: setiap area register dipetakan ke
kontrol MASVS dan test case MASTG yang relevan, sehingga cakupan bisa
diaudit — area tanpa test yang diperiksa terlihat sebagai lubang,
bukan terlupakan diam-diam. MobSF boleh dipakai sebagai alat bantu
inventaris; keluarannya tidak pernah dikutip sebagai temuan.
Tool: `jadx`, `apktool`, `@electron/asar`, `ripgrep`, Ghidra.

**Routing berikutnya:** komponen rentan dikenal → observasi runtime (5) untuk bukti perilaku, bukan klaim versi saja.

## Observasi runtime & perekaman bukti


Bandingkan register dengan perilaku nyata aplikasi, pada perangkat/VM
milik sendiri, dua akun uji bila aturan program mengizinkan, dan
penanda sintetis yang bisa dikenali. Jalani urutan status ini dan
amati di setiap transisinya: masuk → ganti akun → aksi sensitif →
keluar → pemulihan/pencabutan yang relevan. Amati lewat jalur normal
dulu — `adb logcat`, `strace`/Procmon, DevTools, log aplikasi —
sebelum instrumentasi; instrumentasi (Frida/Objection, mengikuti pola
skill `mastg` Grapefruit: audit terstruktur pada aplikasi yang
berjalan, temuan dicatat dengan bukti runtime + ID test OWASP) adalah
eskalasi bila observasi normal tidak bisa memutuskan, dan hanya pada
build/perangkat kita sesuai catatan Seksi 1.

**Paket bukti per kandidat:** versi/build + SHA-256 artefak, OS dan
perangkat, peran akun uji, aturan yang diharapkan, perilaku yang
teramati, dan pembersihan sesudahnya. Untuk pengiriman yang menuntut
rekaman: satu rekaman pendek yang memuat tiga hal berurutan — status
akun awal, aksi/transisi yang diuji, status keamanan yang dihasilkan —
dipadankan dengan cuplikan log/trace yang sudah diredaksi atau
referensi statis dari register. Kredensial dan data pribadi diredaksi
saat perekaman, bukan sesudahnya. Pacing jaringan dan aturan berhenti
di 429 dari jalur Web2 berlaku penuh untuk trafik aplikasi.

**Routing berikutnya:** perilaku terbukti → kualifikasi (7); lalu lintas backend → inventaris backend (6).

## Inventaris backend & paritas lintas klien


Setiap endpoint yang dipanggil aplikasi diikat ke fitur produknya:
metode, templat rute, versi API, mekanisme autentikasi, konteks
tenant, dan aksi UI yang memicunya — digabung dari artefak statis dan
trafik alur resmi aplikasi (DevTools/`mitmproxy` bila intersepsi
diizinkan aturan program). Endpoint khusus aplikasi adalah item
inventaris, bukan kerentanan; ia naik kelas hanya bila kontrol
servernya terbukti hilang atau tidak konsisten.

Paritasnya diuji dengan worksheet famili 13 annex Web2 (operasi
kanonis yang sama di web, aplikasi, dan versi lama), dan asinkronnya
dengan famili 16 (hasil job/ekspor yang hidup lebih lama dari status
keanggotaan). Tiga pola rangkai yang paling sering membayar di jalur
ini: token yang diterbitkan untuk aplikasi diterima permukaan web
tanpa cek audience; operasi yang disembunyikan UI web tetapi diterima
API dari klien aplikasi; dan otorisasi aplikasi yang ditegakkan di
klien (bukan server) sehingga request mentahnya lolos dari konteks
mana pun.

**Routing berikutnya:** delta paritas → famili WEB2 terkait (1/13); API murni → `web-api.md`.

## Kualifikasi temuan & serah-terima laporan


Kandidat keluar dari annex ini dengan enam hal tertulis: prinsipal
yang terdampak, aset yang dilindungi, kontrol yang gagal (dan di
komponen mana seharusnya ia ditegakkan), konsekuensi yang teramati,
tingkat bukti menurut standar di kepala annex (statis / boundary
teramati / dampak terverifikasi), dan status pembersihan perangkat/
akun uji. Sesudah itu alurnya sama dengan jalur lain: gerbang
validasi Fase 5 (termasuk Gate 8/9 dan pernyataan kelas kehilangan
dana — untuk temuan aplikasi biasanya tidak langsung atau tidak ada,
dan dinyatakan apa adanya), format laporan Fase 6 lewat skill
`laporan.md`, dan pengiriman oleh operator sendiri di
Fase 7. Temuan yang hanya kuat di statis ditahan sebagai lead dengan
catatan persisnya: konfirmasi sisi pemilik apa yang akan menaikkannya.

**Akuntansi cakupan ber-ID (pola OWASP MASTG v2, survei
kandidat pola):** kewajiban uji di annex ini
dipetakan tiga lapis dengan ID stabil — kontrol (MASVS) →
kelemahan (MASWE / kelas katalog 30–35) → tes (MASTG) — dan
cakupan dihitung dari ID tes yang benar-benar dieksekusi, bukan
dari kesan "sudah dilihat". Catatan tiap tes memakai format
tetap: Overview, Steps, Observation, Evaluation.

**Routing berikutnya:** lolos kualifikasi → gerbang validasi Fase 5 skill utama, lalu `laporan.md` sebelum draf.
