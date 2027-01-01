# Metode Uji — app-audit

## Format paket uji

Setiap paket uji hanya dijalankan pada emulator/perangkat/build/akun
canary milik sendiri. Paket mengikat satu invariant pada satu varian uji,
satu kontrol, satu oracle state, dan satu batas dampak.

| Kolom | Arti |
|---|---|
| `invariant` | batas komponen, storage, intent, bridge, updater, atau wallet |
| `payload` | intent/berkas/tautan/isian minimal pada fixture canary |
| `kontrol` | jalur sah atau fixture normal yang harus tetap berjalan |
| `oracle` | layar, state, token, proses, atau berkas yang terukur berubah |
| `batas` | build/perangkat/akun/objek canary dan tidak ada aset pengguna lain |

## Routing paket ke kelas

| ID | Kelas/invariant | Metode dan referensi | Paket |
|---|---|---|---|
| APP-IPC-01 | 30 — IPC/deep link hanya melayani pemanggil dan asal yang sah | `ipc-penyimpanan.md` | Exported component, deep link, content provider |
| APP-STOR-01 | 31 — storage/log transport tidak mempertahankan sesi atau data lain | `ipc-penyimpanan.md` | Sisa logout, transport, backup |
| APP-WALLET-01 | 32 — intent wallet menampilkan otoritas yang sama dengan payload | `wallet-native.md` | EIP-712, approval, Permit2, delegasi |
| APP-NATIVE-01 | 33 — input native tidak melampaui alokasi/batas parser | `wallet-native.md` | Aritmetika ukuran, crash, sanitizer |
| APP-UPD-01 | 34 — updater hanya menerima artefak channel/publisher yang sah | `updater-webview.md` | Signature, downgrade, channel binding |
| APP-WEB-01 | 35 — renderer WebView tidak mengeksekusi/menjembatani asal asing | `updater-webview.md` | Context bridge, origin, CSP, sandbox |

## Prompt eksekusi per kelas

Generator prompt menghubungkan ID kelas ke kasus, tool lokal, kontrol,
dan oracle pada referensi terkait:

```bash
python3 ../hunt-methodology/scripts/tool_prompt.py list --arena app-audit
python3 ../hunt-methodology/scripts/tool_prompt.py prompt app-audit APP-IPC-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

Perintah dinamis dijalankan hanya terhadap build dan device/emulator milik
sendiri. Generator hanya mencetak prompt; ia tidak menjalankan ADB, Frida,
atau payload.

## Toolchain & lab

Repo ini tidak memasang atau menjamin ketersediaan tool eksternal.
Sebelum uji, verifikasi secara lokal tool yang diperlukan (misalnya
jadx, apktool, mitmproxy, Frida/Objection, `@electron/asar`, `adb`,
JDK, emulator, atau MobSF) dan ikuti aturan program tentang otomasi.
Jika tool tidak tersedia, tandai metodenya belum diuji/terblokir;
jangan menganggap hasil statis sebagai uji dinamis.

Lab canary dan kontrol negatif per metode sebaiknya mencakup:
injeksi canary; account-flow (paritas web, ikatan biometrik+fallback, isolasi
multi-akun penanda A di sesi B, sisa sesi/cookie WebView/rute push
sesudah logout) + permukaan terautentikasi (deep link sesudah login
— otorisasi sebelum muat data, jembatan WebView asal+siklus
navigasi, intent wallet metadata tak dikenal gagal tertutup,
backup/restore ikatan akun, updater tanda tangan/downgrade/kanal,
triase crash parser terkendali vs DoS, matriks pemanggil komponen
exported, push pratinjau+otorisasi ketuk); WebView
frame-scope/principal receipt, EIP-7702 delegation persistence,
dan updater channel/publisher binding. Setiap skenario dijalankan
pada build/perangkat sendiri dengan objek canary dan kontrol pasangan.


## Sideload & prerelease

- **DLL/dylib sideloading:**library canary penanda di direktori aplikasi/cwd salinan sendiri; terbukti bila dimuat dan jalan sebagai aplikasi. Kontrol: path absolut/signature validation.
- **Electron prerelease unsigned:**mock update lokal sajikan versi lebih tinggi tanpa signature di channel prerelease; terbukti bila diunduh/dijalankan. Kontrol: signature salah ditolak semua channel.


## Metode tambahan

- **Autofill/credential-provider domain binding:**Aset/input: aplikasi canary + clone/associated-domain tak cocok yang meminta kredensial autofill/passkey canary. Kontrol negatif: aplikasi/origin terdaftar yang benar menerima tawaran kredensial. Vonis: TERBUKTI bila kredensial canary ditawarkan/diisi ke clone berdomain tak cocok; tidak terbukti bila hanya daftar kosong atau peringatan domain menghalangi pengisian. Batas izin: perangkat, aplikasi clone, dan kredensial canary sendiri.
- **Share-extension file-URL ingestion:**Aset/input: share target/extension aplikasi, berkas canary dibagikan sebagai file URL dengan nama/path traversal (`../`, symlink, nama ganda). Kontrol negatif: berkas canary bernama normal tersimpan di sandbox tujuan. Vonis: TERBUKTI bila berkas tertulis/terbaca di luar sandbox share atau menimpa berkas canary lain; tidak terbukti bila nama dinormalisasi dan ditolak. Batas izin: build/perangkat sendiri, berkas penanda sendiri.


## Metode tool — apktool & bundletool

- **apktool **komponen exported tanpa permission yang bisa dipanggil
  aplikasi canary lain; resource/config bocor nilai lingkungan non-publik; diff
  dua versi APK untuk komponen/permission baru. Kontrol: komponen non-exported,
  build publik bersih, versi sama.
- **bundletool **split/dynamic module tersembunyi berisi permukaan
  baru; matriks konfigurasi split (bahasa/densitas/ABI) beda isi; manifest dump
  beda varian permission/komponen. Kontrol: modul utama, konfigurasi sama,
  varian sama. Build/perangkat canary sendiri; hasil mentah = lead.


## Metode tool — jadx & frida

- **jadx **secret/endpoint bundle, WebView/JS interface,
  diff permukaan dua versi APK. Kontrol: build bersih diam, versi sama
  diff kosong.
- **frida **hook root/pinning check, matriks return fungsi
  keamanan, late-attach. Kontrol: tanpa hook perilaku normal, fungsi
  jinak tidak berubah.
- Perangkat/akun canary sendiri saja; hasil tool = lead, vonis dari
  bukti terukur + kontrol bersih.


## Templat uji siap pakai

Jalankan di device/emulator sendiri dengan akun canary. Penanda
unik tiap putaran, misalnya `CANARY-7f3a`. Setiap perintah uji
berpasangan dengan kontrol yang seharusnya ditolak/diam.

**APP-IPC-01 — komponen exported hanya dapat dipanggil pemanggil sah.**
Activity/service/receiver yang tidak seharusnya
bisa dipanggil aplikasi lain:

```bash
adb shell am start -n <paket>/<activity> --es canary CANARY-7f3a
adb shell am startservice -n <paket>/<service> --es canary CANARY-7f3a
adb shell am broadcast -a <aksi> --es canary CANARY-7f3a
```

Kontrol: komponen non-exported yang sama. Sinyal: layar/fungsi
sensitif terbuka atau penanda diproses tanpa login canary.

**APP-IPC-01 — deep link tidak melewati login atau batas origin.**
Tautan dari luar tidak boleh melompat melewati login
atau membuka WebView ke alamat sembarang:

```bash
adb shell am start -a android.intent.action.VIEW \
  -d "<skema>://<host>/canary?next=https://<domain-canary-sendiri>/CANARY-7f3a"
```

Kontrol: deep link resmi aplikasi. Sinyal: halaman canary termuat
di dalam aplikasi atau sesi canary terbawa ke alamat penanda.

**APP-STOR-01 — content provider tidak membuka data lain.**
Data akun canary tidak boleh terbaca aplikasi lain:

```bash
adb shell content query --uri content://<authority>/<tabel-canary>
```

Kontrol: tabel yang memang publik. Sinyal: baris milik canary
terbaca tanpa izin.

**APP-WEB-01 — WebView/bridge hanya melayani origin dan konteks sah.**
Halaman penanda milik sendiri memeriksa jembatan JS:

```html
<script>document.title = 'CANARY-7f3a';</script>
```

Muat halaman itu lewat jalur yang ditemukan (deep link/redirect),
catat objek jembatan apa saja yang terlihat dari halaman penanda.
Kontrol: halaman resmi aplikasi. Sinyal: halaman luar bisa
memanggil jembatan yang menyentuh sesi/data canary.

**APP-STOR-01 — logout tidak meninggalkan sesi/data canary.**
Sesudah logout canary, sisa data tidak boleh tertinggal:

```bash
adb shell run-as <paket> ls -R files/ shared_prefs/ databases/
```

Hanya paket debug/canary sendiri. Sinyal: token/sesi canary masih
ada sesudah logout. Kontrol: keadaan sebelum login.

**APP-UPD-01 — updater menolak artefak palsu/downgrade.**
Paket pembaruan palsu bertanda penanda harus ditolak
tanda tangannya; uji hanya di build canary sendiri, jangan pernah
mengarahkan updater produksi ke server kita.

**APP-WALLET-01 — tampilan wallet setia terhadap intent.**
Gunakan dApp fixture sendiri dan akun/testnet canary:

```text
domain: { name: "<dApp-canary>", version: "1", chainId: <chain-canary>, verifyingContract: "<kontrak-canary>" }
message:
  spender: "<spender-canary>"
  value: 1
  deadline: <deadline-canary>
```

Kontrol: tampilkan ulang nilai normal yang berbeda dan bandingkan
digest; payload dan layar harus sama untuk spender, nilai, dan deadline.
Sinyal: salah satu field otoritas berubah di digest tetapi tidak
terbaca setia di layar. Jangan meminta persetujuan yang menarik aset
riil.

**APP-NATIVE-01 — input native tidak melampaui alokasi/batas parser.**
Masukkan fixture berukuran bertahap ke parser/jalur telanjang
(bukan data pengguna):

```text
count=1, size=16
count=16, size=16
count=65536, size=4
count=4096, size=1024
```

Kontrol: nilai normal dan ukuran tepat-dalam-batas. Jalankan dengan
sanitizer/ASan bila tersedia dan ukur alokasi serta panjang salinan.
Sinyal: panic, overflow, OOB, atau alokasi jauh lebih kecil dari data
yang disalin. Jangan uji dengan fuzzer bising pada proses produksi.

Catatan tiap uji: versi build, perintah persis, hasil uji, hasil
kontrol, screenshot/log teredaksi, vonis satu baris.
