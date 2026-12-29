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
