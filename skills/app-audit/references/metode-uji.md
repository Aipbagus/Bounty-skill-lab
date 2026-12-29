# Metode Uji — app-audit

## Toolchain & lab

Terpasang: jadx, apktool, mitmproxy, Frida+Objection,
@electron/asar, adb; status
`~/workspace/tools/app-toolchain/STATUS.md`, JAVA_HOME JDK 21
`~/workspace/tools/jdk21/`. Ghidra sengaja tidak (RAM VM).
MobSF/scrcpy/emulator tidak tercatat terpasang — periksa STATUS.md
sebelum mengandalkannya. Lab (oracle canary, kontrol negatif per
metode): ****injeksi canary; ****
account-flow (paritas web, ikatan biometrik+fallback, isolasi
multi-akun penanda A di sesi B, sisa sesi/cookie WebView/rute push
sesudah logout) + permukaan terautentikasi (deep link sesudah login
— otorisasi sebelum muat data, jembatan WebView asal+siklus
navigasi, intent wallet metadata tak dikenal gagal tertutup,
backup/restore ikatan akun, updater tanda tangan/downgrade/kanal,
triase crash parser terkendali vs DoS, matriks pemanggil komponen
exported, push pratinjau+otorisasi ketuk); ****WebView
frame-scope/principal receipt, EIP-7702 delegation persistence,
updater channel/publisher binding.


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

Komponen exported — activity/service/receiver yang tidak seharusnya
bisa dipanggil aplikasi lain:

```bash
adb shell am start -n <paket>/<activity> --es canary CANARY-7f3a
adb shell am startservice -n <paket>/<service> --es canary CANARY-7f3a
adb shell am broadcast -a <aksi> --es canary CANARY-7f3a
```

Kontrol: komponen non-exported yang sama. Sinyal: layar/fungsi
sensitif terbuka atau penanda diproses tanpa login canary.

Deep link — tautan dari luar tidak boleh melompat melewati login
atau membuka WebView ke alamat sembarang:

```bash
adb shell am start -a android.intent.action.VIEW \
  -d "<skema>://<host>/canary?next=https://<domain-canary-sendiri>/CANARY-7f3a"
```

Kontrol: deep link resmi aplikasi. Sinyal: halaman canary termuat
di dalam aplikasi atau sesi canary terbawa ke alamat penanda.

Content provider — data akun canary tidak boleh terbaca aplikasi lain:

```bash
adb shell content query --uri content://<authority>/<tabel-canary>
```

Kontrol: tabel yang memang publik. Sinyal: baris milik canary
terbaca tanpa izin.

WebView — halaman penanda milik sendiri memeriksa jembatan JS:

```html
<script>document.title = 'CANARY-7f3a';</script>
```

Muat halaman itu lewat jalur yang ditemukan (deep link/redirect),
catat objek jembatan apa saja yang terlihat dari halaman penanda.
Kontrol: halaman resmi aplikasi. Sinyal: halaman luar bisa
memanggil jembatan yang menyentuh sesi/data canary.

Penyimpanan — sesudah logout canary, sisa data tidak boleh tertinggal:

```bash
adb shell run-as <paket> ls -R files/ shared_prefs/ databases/
```

Hanya paket debug/canary sendiri. Sinyal: token/sesi canary masih
ada sesudah logout. Kontrol: keadaan sebelum login.

Updater — paket pembaruan palsu bertanda penanda harus ditolak
tanda tangannya; uji hanya di build canary sendiri, jangan pernah
mengarahkan updater produksi ke server kita.

Catatan tiap uji: versi build, perintah persis, hasil uji, hasil
kontrol, screenshot/log teredaksi, vonis satu baris.
