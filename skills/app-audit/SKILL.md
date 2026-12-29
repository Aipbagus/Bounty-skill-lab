---
name: app-audit
description: >-
  Audit aplikasi mobile/desktop/Electron: IPC, penyimpanan, updater, WebView, wallet native. Muat saat target aplikasi.
---

# Arena Aplikasi

Metodologi + katalog kelas aplikasi di **Fase 3**: Android/iOS,
Electron, desktop native, ekstensi browser, wallet. Sisi klien di
sini; API backend di `../web-api-audit/SKILL.md` via inventaris backend/paritas
dan famili 13/16 annex Web2.

Research-first, pola ditulis ulang (tanpa menyalin teks/payload/
kode) dari OWASP MASTG (CC-BY-SA-4.0), skill `mastg`
ChiChou/grapefruit (MIT), Doyensec Electron Checklist, dan
kerangka wallet CertiK, dilengkapi rancangan alur analisis API
berbayar. Riset:
`~/workspace/research_notes/web2-app-ideation-20261130/`.

Prioritas di Linux: **Android dan Electron dulu**. iOS/desktop
native dipetakan, tetapi review artefak di Linux bukan konfirmasi
perangkat. Korpus bugbounty.wiki (4 Des 2026): mobile 1.492
laporan, median $1.500, top $14k; memory corruption 25.250, median
$4.000, top $250k. Playbook lima bagian: loop inti, permukaan,
cek cepat, sering terlewat, routing (pola Cybermes, Apache-2.0).
Semua pola **kandidat pola**
sampai gerbang promosi Fase 8 `../hunt-methodology/SKILL.md` terpenuhi.

## Standar bukti

- **Tiga tingkat, jangan dicampur:** (1) *lead statis* dari
  dekompilasi/artefak; (2) *perilaku boundary teramati* pada
  perangkat/VM kita dengan akun uji kita; (3) *dampak
  terverifikasi* pada prinsipal/aset yang dilindungi. Hanya
  tingkat 3 boleh berlabel validasi Fase 5 (`poc_verified`/
  `replay_stable`); dekompilasi saja tidak pernah cukup.
- **Komponen terekspos bukan temuan.** Wajib dijawab: siapa
  mengendalikan inputnya, aksi/data terlindungi apa yang
  dipertaruhkan, kontrol apa yang absen/salah tempat. Tanpa
  ketiganya, tetap lead.
- **Anti-hype:** ketiadaan/kelemahan certificate pinning bukan
  temuan (kondisi uji, bukan pelanggaran); identifier klien yang
  bisa dibalik (API key publik per-desain) bukan "hardcoded
  secret" — yang dihitung nilai yang benar-benar mengotorisasi;
  cache/database yang hanya bisa dibaca aplikasi itu sendiri bukan
  kebocoran lintas-prinsipal; flag debug dan output scanner
  (termasuk MobSF) adalah lead sampai boundary terbukti.
- **Hanya perangkat, akun, artefak kita** (data canary).
  Instrumentasi/bypass proteksi (pinning, root/jailbreak detection)
  hanya pada build/perangkat kita dan bila aturan program tidak
  melarangnya — sebagian program melarang modifikasi biner, baca di
  Fase 1. Aplikasi tanpa program bounty: tanpa izin tertulis,
  riset pasif publik saja (kasus Tangent).
- **Impacts in Scope dan Gate 8/9/10 berlaku:** tanpa baris impact
  yang membayar = lead; tracker/deprecation/versi beredar dicek
  sebelum paket disusun.

## Pipeline

**1. Scope & lingkungan.** Tetapkan tertulis sebelum menyentuh
artefak: build yang diizinkan (distribusi resmi program vs build
pemilik), versi minimum in-scope, perangkat/OS uji, akun uji
(peran/tenant), instrumentasi/modifikasi diizinkan atau tidak,
syarat bukti program (sering: rekaman layar dan/atau hash
perilaku di perangkat — catat formatnya agar tahap 5
mengumpulkannya sejak awal). Wallet: hanya key/dana uji yang bisa
dibuang, tidak pernah key berisi dana nyata, tidak pernah materi
pemulihan dalam bukti. *Routing:* scope terkunci → intake; web
pendamping → `../web-api-audit/SKILL.md`.

**2. Intake & provenance.** Catat platform, versi/build, ID
paket/bundle, sumber perolehan (tautan resmi program/store/rilis
GitHub), status tanda tangan, dan **SHA-256 artefak**. Build yang
tidak bisa ditautkan ke rilis resmi tidak bisa dilaporkan. Versi
diuji dicatat berdampingan versi yang beredar saat laporan
ditulis; selisih dinyatakan terbuka (pasangan Gate 9/10).
*Routing:* terverifikasi → peta permukaan; provenance meragukan →
berhenti.

**3. Peta permukaan per platform** (boundary dulu):
- **Android:** titik masuk exported (activity/service/receiver/
  provider, App Links, skema kustom) — handler mengautentikasi aksi
  atau percaya pengirim?; WebView (navigasi, bridge JS, asal konten
  yang mencapai method berprivilese); siklus hidup data (log,
  allowBackup, notifikasi, clipboard, penyimpanan bersama) lintas
  logout/ganti akun; provenance tanda tangan + batas SDK pihak
  ketiga (SDK penerima token sesi mewarisi kepercayaan penuh);
  injeksi canary lab P-050–P-053 (ContentProvider
  selection/sortOrder, intent extra/deep-link, JS-bridge URL asing,
  query lokal/SQLCipher/log — berhenti pada penanda yang
  menyeberang batas). Tool: `jadx`, `apktool`/`apkanalyzer`,
  `apksigner`, `adb` + perangkat sendiri (`scrcpy` bila terpasang).
- **iOS:** Universal Links/skema kustom/ekstensi/share; state
  bersama (Keychain access group, App Groups, pasteboard, pratinjau
  notifikasi); navigasi `WKWebView` + handler pesan skrip (siapa
  boleh memanggil, data apa); pengecualian ATS, entitlement, tanda
  tangan. Di Linux `plistlib`/`llvm-objdump`; bukti runtime butuh
  iPhone nyata (Mac+Xcode untuk simulator), statis-only dilabeli
  begitu.
- **Electron:** **XSS biasa berdampak RCE** — periksa jembatannya
  dulu (Doyensec): inventaris `contextBridge`/kanal IPC dan titik
  validasi pengirim/frame/argumen; konten remote & integrasi
  (`openExternal`, protokol kustom, unduhan, akses file);
  konfigurasi (`nodeIntegration`, `contextIsolation`, sandbox,
  penimpaan verifikasi sertifikat, permission handler, versi) —
  register, bukan temuan otomatis; update (kanal, tanda tangan
  paket, rollback; pasangan famili 18 Web2). Tool:
  `@electron/asar`, `ripgrep`, DevTools, `strace`/Procmon.
- **Desktop native:** boundary privilese (service/helper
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
- **Wallet:** ikuti kunci/datanya dulu (CertiK), checklist platform
  sesudahnya: pembangkitan seed/kunci (entropi, derivasi);
  penyimpanan (Keychain/Keystore, atribut akses, persistensi
  sesudah uninstall, backup cloud); node/RPC tepercaya bawaan siapa
  dan node jahat bisa apa (saldo palsu, sensor, arahkan tanda
  tangan); **permintaan → tampilan → tanda tangan** mengikat origin,
  chain, akun, penerima, maksud — selisih tampil vs ditandatangani
  adalah kelas utama; sesi koneksi (izin WalletConnect/provider,
  ganti chain/akun, disconnect, persetujuan basi); kebocoran (log,
  clipboard, snapshot latar, notifikasi, data ke server terpusat).
  Tool: DevTools ekstensi, tool platform, Anvil + key buang.

*Routing:* terpetakan → register; backend terlihat → inventaris
backend + `../web-api-audit/SKILL.md`.

**4. Register komponen statis** — register, bukan daftar temuan.
Satu baris per komponen: lokasi → **input → pemanggil → penegak
kontrol → aksi/data dilindungi → status review**. Masuk: titik
masuk, jembatan renderer/IPC/WebView, penyimpanan, helper
berprivilese, updater, klien API (host/versi/autentikasi). Petakan
tiap area ke kontrol MASVS + test case MASTG agar lubang cakupan
terlihat. MobSF untuk inventaris saja, keluarannya tidak pernah
dikutip sebagai temuan. Tool: `jadx`, `apktool`, `@electron/asar`,
`ripgrep`. *Routing:* komponen rentan → observasi runtime, bukan
klaim versi.

**5. Observasi runtime & bukti.** Perangkat/VM sendiri, dua akun
uji bila diizinkan, penanda sintetis; amati tiap transisi: masuk →
ganti akun → aksi sensitif → keluar → pemulihan/pencabutan. Jalur
normal dulu (`adb logcat`, `strace`/Procmon, DevTools, log
aplikasi); instrumentasi Frida/Objection (pola `mastg` Grapefruit:
audit terstruktur aplikasi berjalan, bukti runtime + ID test
OWASP) hanya eskalasi bila observasi normal tak memutuskan, pada
build/perangkat kita sesuai tahap 1. **Paket bukti:** versi/build +
SHA-256, OS/perangkat, peran akun, aturan yang diharapkan,
perilaku teramati, pembersihan. Rekaman yang dituntut program: satu
rekaman pendek — status akun awal, aksi/transisi diuji, status
keamanan hasil — plus log/trace teredaksi atau referensi register;
redaksi saat perekaman, bukan sesudahnya. Pacing/berhenti-di-429
Web2 berlaku penuh. *Routing:* terbukti → kualifikasi; trafik
backend → inventaris.

**6. Inventaris backend & paritas.** Tiap endpoint diikat ke fitur:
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
famili Web2 1/13; API murni → `../web-api-audit/SKILL.md`.

**7. Kualifikasi & serah-terima.** Kandidat keluar dengan enam hal:
prinsipal terdampak, aset dilindungi, kontrol yang gagal (+ di
komponen mana seharusnya), konsekuensi teramati, tingkat bukti,
status pembersihan. Lalu gerbang Fase 5 (Gate 8/9/10; kelas
kehilangan dana — biasanya tidak langsung/tidak ada, apa adanya),
format Fase 6 via `../report-writing/SKILL.md`, kirim oleh operator sendiri Fase 7.
Statis-saja ditahan sebagai lead + catatan konfirmasi pemilik apa
yang menaikkannya. **Akuntansi ber-ID (MASTG v2):** kontrol (MASVS)
→ kelemahan (MASWE/kelas 30–35) → tes (MASTG); cakupan dari ID tes
yang dieksekusi, catatan tes: Overview, Steps, Observation,
Evaluation. Pass pertama: satu aplikasi Android/Electron berbagi
API dengan web, satu operasi sensitif lintas klien + satu transisi
identitas — register + paritas + paket bukti rapi = metodologi
berulang, temuan atau bukan.

## Kelas

Permukaan: mobile; desktop/Electron; ekstensi browser;
wallet/signing. Pendalaman tiap kelas di berkas detail akhir.

### 30. IPC, deep link & privileged bridge
- **Permukaan/bentuk:** mobile/Electron/ekstensi; komponen
  ter-export menerima pemanggil tak sah (intent/provider/URL
  scheme), deep link memicu aksi sensitif tanpa konfirmasi,
  renderer diberi fungsi native berlebih (nodeIntegration, preload
  longgar), pesan ekstensi dipercaya tanpa validasi pengirim.
- **Severity:** Rendah–Kritis. Naik: konten jarak jauh mencapai
  aksi native istimewa (ATO Telegram Desktop satu klik via injeksi
  IPC, wiki Okt 2026). Turun: akses lokal berhak setara.
- **Bukti minimum:** versi, identitas pemanggil, kebijakan boundary
  seharusnya, operasi sensitif benar-benar tercapai di perangkat
  uji sendiri.
- **Alur uji:** 1) Inventaris komponen ter-export (manifes/
  Info.plist) + bridge bundle (asar). 2) Panggil dari konteks tak
  berhak (aplikasi uji, adb, halaman web), catat yang merespons.
  3) Deep link: aksi tanpa konfirmasi, parameter dipercaya.
  4) Electron: fungsi preload terekspos, asal konten dibatasi?
  5) Buktikan operasi tercapai, rekam versi+pemanggil.
- **Tool:** jadx/apktool, adb, Frida, @electron/asar.
- **Contoh nyata (wiki):** Telegram Desktop di atas; Android
  tersering content provider ter-export membocorkan data; Capacitor
  — deep link terverifikasi menavigasi WebView ke interceptor HTTP
  internal melayani URL penyerang di origin localhost tepercaya, JS
  bridge native penuh; VPN mobile — callback fqdn tanpa validasi
  mengalihkan API registrasi ke server penyerang (bocor nomor
  telepon/MAC/GUID saat login). Korpus mobile (171): deep link 29,
  URL intent 18, spoofing address bar 11, Frida 11. Uji kunci:
  WebView melampirkan header token ke halaman yang dimuatnya? Bila
  ya, deep link liar = pencurian sesi.
- **Detail:** `references/ipc-penyimpanan.md`, kelas 30.

### 31. Penyimpanan lokal, log & transport
- **Permukaan/bentuk:** mobile/desktop/wallet; token/kunci di log,
  backup, plaintext; Keychain/Keystore dilewati; pinning/validasi
  endpoint cacat; data sensitif di clipboard/cache WebView.
- **Severity:** Rendah–Tinggi. Naik: secret portabel berhak luas.
  Turun: butuh root/akses fisik penuh atau data nonrahasia.
- **Bukti minimum:** prasyarat perangkat/jaringan jujur, lokasi
  penyimpanan, redaksi, jenis/masa berlaku secret, konsekuensi
  terbukti.
- **Alur uji:** 1) Sesudah pakai akun uji, periksa direktori data
  (shared_prefs/plist, database, cache, log). 2) Ikut backup?
  Bendera backup data sensitif? 3) Transport via mitmproxy:
  pinning, sertifikat pengguna diterima? 4) Klasifikasi secret:
  portabel/terikat perangkat, masa berlaku, hak. 5) Buktikan
  konsekuensi minimal (token konteks kedua) sesuai izin.
- **Tool:** jadx, mitmproxy, Frida/Objection, adb.
- **Contoh nyata:** token sesi panjang plaintext, lead tersering;
  naik kelas hanya bila portabel + berhak luas.
- **Detail:** `references/ipc-penyimpanan.md`, kelas 31.

### 32. Integritas intent wallet
- **Permukaan/bentuk:** wallet/ekstensi signing; tampilan ≠ yang
  ditandatangani (blind signing, payload tak ditampilkan setia),
  origin tak terikat persetujuan, akun/jaringan berubah tanpa
  konfirmasi ulang, EIP-712/permit di-replay lintas domain.
- **Severity:** Sedang–Kritis. Naik: persetujuan tampak wajar
  memberi otoritas aset nyata. Turun: label kosmetik.
- **Bukti minimum:** versi, tangkapan UI, intent terdekode
  disunting, origin/akun/jaringan, konsekuensi izin terbukti —
  wallet uji sendiri.
- **Alur uji:** 1) Dari dApp uji, minta tanda tangan tiap intent
  (transaksi/pesan/EIP-712/permit), bandingkan tampilan vs payload
  terdekode. 2) Ubah parameter di luar tampilan (penerima/spender/
  nilai/deadline), UI berubah setia? 3) Ganti jaringan/akun tengah
  alur, pengikatan ulang? 4) Replay lintas domain/chain. 5) Rekam
  UI+payload berdampingan.
- **Tool:** dApp uji sendiri, dekoder calldata/EIP-712 (cast+skrip),
  mitmproxy.
- **Contoh nyata (wiki):** persetujuan token tak terbatas tampil
  sebagai jumlah kecil; nilai pada selisih tampilan vs otoritas
  (rantai WebView rewards → takeover di kelas 35).
- **Detail:** `references/wallet-native.md`, kelas 32.

### 33. Memory safety (native)
- **Permukaan/bentuk:** desktop native/mobile/firmware; OOB
  read/write, use-after-free, integer overflow alokasi, type
  confusion di parser berkas/protokol/codec.
- **Severity:** Rendah–Kritis. Naik: input jarak jauh + pelanggaran
  terkendali terbukti. Crash lokal saja menurunkan — **crash bukan
  bukti RCE**.
- **Bukti minimum:** build/platform persis, stack trace/sanitizer,
  jalur keterjangkauan input, dampak teramati.
- **Alur uji:** 1) Petakan parser input tak tepercaya. 2) Fuzzing
  terarah (mutasi berkas sah), build sanitizer bila ada, atau
  pantau crash rilis. 3) Triage: input mengendalikan alamat/panjang,
  baca/tulis luar batas? 4) Crash jinak vs pelanggaran terkendali —
  hanya kedua naik. 5) Catat build + stack trace.
- **Tool:** fuzzer mutasi (Python + benih), sanitizer platform.
- **Contoh nyata (wiki):** kelas terbesar korpus (25.250, top
  $250k), didominasi browser/kernel; realistis bagi kami parser
  berkas desktop, race→use-after-free. Kebocoran memori parser:
  kernel/driver 620, mesin browser 490 — nilai pada crash yang
  mencapai data.
- **Detail:** `references/wallet-native.md`, kelas 33.

### 34. Updater & installer
- **Permukaan/bentuk:** desktop/Electron, bug hidup *sesudah*
  terpasang; update tanpa verifikasi tanda tangan benar, kanal tak
  aman, tulis ke lokasi yang bisa ditimpa user biasa (privilege
  escalation), rollback versi rentan.
- **Severity:** Sedang–Kritis. Naik: user biasa/penyerang jaringan
  mencapai eksekusi admin/sistem.
- **Bukti minimum:** versi, mekanisme manifes→eksekusi, titik
  verifikasi gagal, hak akhir tercapai di mesin uji sendiri.
- **Alur uji:** 1) Petakan manifes/unduhan/verifikasi (gagal →
  apa?)/penulisan/eksekusi. 2) Manifes server uji, paket tak
  tertandatangani/hash salah, jalur tulis user biasa. 3) Tawarkan
  versi lama rentan. 4) Buktikan hak akhir.
- **Tool:** server HTTP uji sendiri, mitmproxy, asar.
- **Contoh nyata:** updater cek hash tanpa tanda tangan penerbit,
  atau tulis direktori bersama sebelum eksekusi admin. Korpus RCE
  pembaruan firmware/perintah perangkat 377 teknik; bentuk terbukti
  menyamar server pembaruan HTTP polos menyajikan arsip/skrip ke
  updater terjadwal — uji kanal, tanda tangan, penolakan downgrade
  dulu.
- **Detail:** `references/updater-webview.md`, kelas 34.

### 35. Kepercayaan WebView & konten tertanam
- **Permukaan/bentuk:** mobile/desktop; bridge JS terbuka ke konten
  tak tepercaya, navigasi keluar domain diizinkan sambil membawa
  sesi, file:// / skema kustom bocor ke web.
- **Severity:** Sedang–Kritis. Naik: konten web sembarang mencapai
  bridge/sesi (rantai 4 bug WebView rewards → ATO, wiki Jul 2026).
- **Bukti minimum:** halaman uji membuktikan jangkauan bridge/sesi,
  batas domain seharusnya, dampak akhir.
- **Alur uji:** 1) Inventaris WebView/bridge/domain dari kode.
  2) Muat halaman uji via deep link/redirect sah, panggil bridge
  dari origin asing. 3) Pelarian navigasi redirect keluar domain
  sambil membawa sesi. 4) Skema file://, intent://, kustom dari web.
  5) Buktikan dampak (data akun uji/aksi atas nama sesi).
- **Tool:** jadx/asar, halaman uji sendiri, mitmproxy, Frida.
- **Contoh nyata (wiki):** "From a 'Hey, {name}' Banner to Full
  Account Takeover" (Jul 2026).
- **Detail:** `references/updater-webview.md`, kelas 35.

## Toolchain & lab

Terpasang 2026-12-02: jadx, apktool, mitmproxy, Frida+Objection,
@electron/asar, adb; status
`~/workspace/tools/app-toolchain/STATUS.md`, JAVA_HOME JDK 21
`~/workspace/tools/jdk21/`. Ghidra sengaja tidak (RAM VM).
MobSF/scrcpy/emulator tidak tercatat terpasang — periksa STATUS.md
sebelum mengandalkannya. Lab (oracle canary, kontrol negatif per
metode): **P-050–P-053** injeksi canary; **P-100–P-111**
account-flow (paritas web, ikatan biometrik+fallback, isolasi
multi-akun penanda A di sesi B, sisa sesi/cookie WebView/rute push
sesudah logout) + permukaan terautentikasi (deep link sesudah login
— otorisasi sebelum muat data, jembatan WebView asal+siklus
navigasi, intent wallet metadata tak dikenal gagal tertutup,
backup/restore ikatan akun, updater tanda tangan/downgrade/kanal,
triase crash parser terkendali vs DoS, matriks pemanggil komponen
exported, push pratinjau+otorisasi ketuk); **P-218–P-221** WebView
frame-scope/principal receipt, EIP-7702 delegation persistence,
updater channel/publisher binding.

## Detail Files

- `~/workspace/custom-skills/hunt/references/ipc-penyimpanan.md`
  — kelas 30–31: cara kerja seharusnya, pola berhasil, jalur per
  tahap (deep link, parameter, komponen ter-export, Electron,
  ContentProvider; kredensial, backup/restore, TLS,
  log/clipboard/cache, SQLCipher), pertahanan auditor
  (MASVS-PLATFORM-1, STORAGE/NETWORK). Buka dengan `muse.read` saat
  menguji IPC/deep link/penyimpanan atau rekomendasi kelas 30/31.
- `~/workspace/custom-skills/hunt/references/wallet-native.md`
  — kelas 32–33, struktur sama: permintaan dApp, tampilan
  persetujuan, origin–akun–chain, penandatanganan; parsing,
  aritmetika ukuran, siklus hidup objek, protokol/IOCTL. Buka
  dengan `muse.read` saat menguji wallet/memory safety atau
  rekomendasi kelas 32/33.
- `~/workspace/custom-skills/hunt/references/updater-webview.md`
  — kelas 34–35, struktur sama: manifes, staging, tanda tangan,
  rollback; navigasi/bridge/skema/konfigurasi WebView
  (MASVS-PLATFORM-2). Buka dengan `muse.read` saat menguji
  updater/WebView atau rekomendasi kelas 34/35.

## Pendalaman 28 Des 2026 — sideload & prerelease (lab P-251–P-252)

- **P-251 DLL/dylib sideloading:** library canary penanda di direktori aplikasi/cwd salinan sendiri; terbukti bila dimuat dan jalan sebagai aplikasi. Kontrol: path absolut/signature validation.
- **P-252 Electron prerelease unsigned:** mock update lokal sajikan versi lebih tinggi tanpa signature di channel prerelease; terbukti bila diunduh/dijalankan. Kontrol: signature salah ditolak semua channel.

## Pendalaman ronde 2b 28 Des 2026 — epoch, 0-RTT, MCP roots

- **Autofill/credential-provider domain binding:** Aset/input: aplikasi canary + clone/associated-domain tak cocok yang meminta kredensial autofill/passkey canary. Kontrol negatif: aplikasi/origin terdaftar yang benar menerima tawaran kredensial. Vonis: TERBUKTI bila kredensial canary ditawarkan/diisi ke clone berdomain tak cocok; tidak terbukti bila hanya daftar kosong atau peringatan domain menghalangi pengisian. Batas izin: perangkat, aplikasi clone, dan kredensial canary sendiri.
- **Share-extension file-URL ingestion:** Aset/input: share target/extension aplikasi, berkas canary dibagikan sebagai file URL dengan nama/path traversal (`../`, symlink, nama ganda). Kontrol negatif: berkas canary bernama normal tersimpan di sandbox tujuan. Vonis: TERBUKTI bila berkas tertulis/terbaca di luar sandbox share atau menimpa berkas canary lain; tidak terbukti bila nama dinormalisasi dan ditolak. Batas izin: build/perangkat sendiri, berkas penanda sendiri.

## Metode per tool 28 Des 2026 — apktool & bundletool dimaksimalkan (lab P-256–P-261)

- **apktool P-256–P-258:** komponen exported tanpa permission yang bisa dipanggil
  aplikasi canary lain; resource/config bocor nilai lingkungan non-publik; diff
  dua versi APK untuk komponen/permission baru. Kontrol: komponen non-exported,
  build publik bersih, versi sama.
- **bundletool P-259–P-261:** split/dynamic module tersembunyi berisi permukaan
  baru; matriks konfigurasi split (bahasa/densitas/ABI) beda isi; manifest dump
  beda varian permission/komponen. Kontrol: modul utama, konfigurasi sama,
  varian sama. Build/perangkat canary sendiri; hasil mentah = lead.

## Metode per tool lanjutan 28 Des 2026 — jadx & frida (lab P-262–P-267)

- **jadx P-262–P-264:** secret/endpoint bundle, WebView/JS interface,
  diff permukaan dua versi APK. Kontrol: build bersih diam, versi sama
  diff kosong.
- **frida P-265–P-267:** hook root/pinning check, matriks return fungsi
  keamanan, late-attach. Kontrol: tanpa hook perilaku normal, fungsi
  jinak tidak berubah.
- Perangkat/akun canary sendiri saja; hasil tool = lead, vonis dari
  bukti terukur + kontrol bersih.
