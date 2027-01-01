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
