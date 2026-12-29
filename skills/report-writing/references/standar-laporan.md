# Standar Laporan dan Pengiriman

## Laporan — Standar laporan (format firma)

**Gerbang riset format (wajib sebelum draf pertama, untuk SEMUA jenis laporan — Web3, Web2, aplikasi, dan lainnya):**jalankan skill `../report-writing/SKILL.md` —
riset dulu alur pelaporan venue itu sendiri (field form, urutannya,
template resmi, panduan isi program), lalu cari laporan disclosed
serupa yang TERBUKTI DITERIMA (disclosed + paid) di bugbounty.wiki
(target/program yang sama → platform yang sama + kelas bug yang sama →
kelas yang sama) dan tulis FORMAT-CARD.md di folder submission temuan.
Format laporan tidak pernah dikarang dari ingatan atau template buatan
sendiri; pola tanpa bukti diterima berstatus hipotesis dan dilabeli. Struktur firma di bawah ini
tetap tulang punggungnya; kartu format mengkalibrasi judul, kepadatan
bukti, kuantifikasi dampak, dan penyajian limitasi terhadap laporan asli
yang benar-benar terbayar di venue itu, agar laporan tidak terbaca spam
atau AI oleh triager (pelajaran penutupan spam Beefy B6-01). Format wajib
platform (Remedy, Immunefi, HackerOne, Guardian) selalu mengalahkan pola
wiki; kalimat laporan disclosed tidak pernah disalin.

**Program yang melarang laporan hasil AI:**larangan itu tidak menghentikan paket — Muse tetap wajib menyediakan **format laporan**(struktur/templat sesuai gerbang riset format di atas: FORMAT-CARD venue, urutan bagian, field yang wajib diisi) dan **PoC**-nya (kode + perintah jalan persis + log hasil) beserta fakta terverifikasi (fungsi/baris/angka dari blok FACTS beku, kelas fund-loss, batas klaim). Batasnya tegas: **teks final laporan ditulis operator sendiri**dengan kata-katanya — yang diserahkan Muse adalah kerangka + PoC + fakta, bukan draf prosa siap kirim untuk ditiru atau dihumanize — dan **submit adalah bagian operator**; Muse tidak pernah submit laporan ke program seperti itu. Selain format + PoC, Muse wajib mengecek **bagaimana dan apa saja yang dibutuhkan untuk melapor di platform/host itu**— aturan venue, field yang wajib diisi, format dan batasnya, pemetaan severity, syarat PoC/bukti, gerbang akun/KYC/fee, dan tenggat — lalu menyerahkan **panduan langkah demi langkah berbahasa Indonesia sederhana**agar operator bisa menulis dan submit sendiri: urutan klik/isi per field, apa yang ditulis di tiap bagian (fakta apa yang masuk ke mana), lampiran apa yang diunggah, dan cek terakhir sebelum tombol kirim ditekan. Pendampingan yang sah: menjelaskan temuan dengan bahasa sederhana, memandu per bagian, dan memeriksa kebenaran fakta teknis dari teks yang operator tulis.

Struktur wajib (Spearbit/Zellic/CodeHawks, disintesis):
**Judul**= kelas + lokasi + dampak dalam satu baris → **Ringkasan**→
**Detail kerentanan**: root cause + baris kode ber-permalink pada commit
pin → **Skenario serangan**: satu paragraf naratif ujung-ke-ujung
(bagaimana penyerang nyata mengeksekusinya di produksi dan apa yang ia
dapat — bukan teks dampak CVSS; ini yang membuat triager "paham" dalam
10 detik) → **Impact**: dua sumbu tertulis, dipetakan ke daftar impact
program, angka terukur di badan teks, plus satu baris eksplisit
**pengguna/aset terdampak**(semua user / semua tenant / satu org / N
endpoint) → **PoC**: kode + perintah jalan persis + log hasil →
**Yang tidak terbukti**: bagian jujur yang wajib ada — apa yang tidak
berhasil dibuktikan dan batas klaimnya; bagian inilah yang membuat
triager memercayai bagian yang terbukti → **Rekomendasi**: perbaikan
gaya-diff yang sesuai filosofi desain protokol (fix yang melawan desain
menurunkan nilai temuan). Isi rekomendasi diambil dari bidang
**"Pola pertahanan (sudut auditor)"**kelas terkait di Katalog Bug
(`~/workspace/references/katalog.md + berkas arena`): kontrol pencegahan konkret kelas itu,
ditulis sebagai pernyataan auditor — kontrol mana yang dibuktikan
ada dan mana yang tidak ada di target — bukan tempelan generik
halaman CWE yang tidak menyentuh kode target (ciri spam/AI yang
dicatat skill `../report-writing/SKILL.md`). Metadata laporan juga mencatat: CWE persis,
privilese yang dibutuhkan dalam satu baris, dan status cek duplikat
(sudah/belum + di mana dicek).

### Angka-dulu pada laporan gaya Immunefi

Aturan kandidat (riset katalog; gerbang promosi
Radar berlaku) atas urutan Struktur wajib di atas **khusus
laporan gaya Immunefi**(dan venue yang template-nya sejalan):
**angka kerugian terukur — disalin dari blok FACTS beku,
termasuk plafon penyerang dan angka bersihnya bila ada —
duduk di baris pembuka Ringkasan, sebelum langkah mekanisme
apa pun disebut.**Mekanisme menjelaskan angka itu; angka
tidak menunggu mekanisme selesai dibaca. Ini penajaman
urutan, bukan perubahan isi: blok catatan verifikasi, "Yang tidak
terbukti", dan aturan salin FACTS tetap persis seperti di
atas, dan format wajib platform (gerbang riset format) tetap
mengalahkan penajaman ini bila template venue memerintahkan
urutan lain. Basis bukti: template review Immunefi di
bugbounty.wiki menaruh angka dampak sebelum langkah teknis,
dan file format Katalog Bug kita mencatat pola yang sama pada
laporan yang terbukti dibayar; penyebab penutupan nomor satu
di korpus adalah klaim melebihi bukti — angka yang duduk di
depan memaksa klaim seukuran buktinya sejak kalimat pertama.
**Uji lapangan:**promosi menuntut ≥2 laporan Immunefi yang
dikirim dengan urutan ini dan diterima triase tanpa permintaan
klarifikasi dampak; hasil venue-nya mengikuti jalur validasi
eksternal Radar seperti biasa.

**Blok catatan verifikasi verifikasi (baku — di kepala setiap laporan, setelah
Ringkasan, sebelum Detail):**tingkat validasi; siapa/apa yang
mereproduksi (nama reviewer / id run); dan tepat satu keadaan:
**terverifikasi / dicoba-tidak-terkonfirmasi / belum dicoba**—
disalin dari record Validasi, bukan ditulis bebas oleh penulis laporan.
Bedakan selalu di blok ini mana fakta yang direproduksi independen
dan mana asersi penulis ("sebagaimana dinilai penulis, belum dinilai
independen" bila memang begitu). Blok ini melengkapi "Yang tidak
terbukti" (batas klaim) dengan asal klaim (catatan verifikasi), dan menjadi
baris pertama yang dibaca operator sebelum memutuskan submit.

**Aturan salin blok FACTS (mengikat):**semua angka, klaim, dan
pemetaan impact di laporan **disalin dari blok FACTS beku**temuan
itu (penutup Validasi) — narasi boleh ditulis di sekitarnya, tetapi
penyimpangan apa pun dari blok beku bukan edit gaya: itu perubahan
fakta dan memaksa re-validasi sebelum paket keluar.

**Blok putusan tercatat (menempel pada paket, bukan tersebar di
chat):**setiap paket membawa blok putusan — putusan reviewer
dua-agen (nama, putusan, alasan, tanggal) dan, setelahnya, keputusan
operator atas paket itu dicatat pada blok yang sama, sehingga riwayat
keputusan menjadi bagian dari artefaknya.

**Cek manifest sebelum paket keluar:**verifikasi ulang
`evidence/MANIFEST.sha256` terhadap file bukti final. Hash yang tidak
cocok = artefak basi — bangun ulang artefaknya dan catat
re-verifikasinya; paket tidak keluar dengan manifest basi.

Aturan gaya: urut severity, paling spesifik dulu; pengulangan se-codebase
digabung jadi satu temuan; bisa dipahami pembaca luar tanpa konteks repo.

**Redaksi bukti — sebelum paket apa pun keluar**(laporan terkirim,
unggahan Drive, atau pesan keluar lainnya): telusuri semua bukti —
screenshot, log, HAR, respons mentah, source PoC — dan cabut
kredensial, token sesi, cookie, API key, header otorisasi, dan data
pribadi yang tidak terkait klaim, termasuk yang tersembunyi di dalam
URL (userinfo, parameter bertanda tangan, kode OAuth) dan di nilai
yang ter-encode. Yang tersisa hanya field yang membuktikan klaim;
nilai yang dicabut diganti penanda `[REDACTED]` agar struktur bukti
tetap terbaca. Langkah ini dicatat sebagai satu baris di checklist
paket: bukti sudah diredaksi / belum.

**Gerbang triase independen — vonis terakhir atas draf (mengikat
sebelum paket dinyatakan siap kirim):**draf laporan dinilai ulang
sebagai triager lini pertama platform yang jujur brutal, terpisah
dari penulisnya: kebijakan submisi diterapkan lebih dulu, klaim yang
masih berlaku direproduksi terhadap target/versi yang benar-benar
beredar (Gate 10), prakondisi penyerang diverifikasi, perilaku
dibedakan dari desain bisnis yang disengaja, dan klasifikasi serta
severity ditetapkan persis sebesar yang didukung bukti. Gerbang ini
verifikasi dan konvergensi, bukan fase eskalasi baru: ia boleh
menurunkan atau menolak klaim yang tidak didukung, tidak pernah
menaikkan severity dari sudut baru yang ditemukan di sini — sudut
baru jadi lead putaran berikutnya. Delta eskalasi pra-gerbang yang
terbukti dan material wajib diintegrasikan dengan mengganti redaksi
yang lebih lemah, bukan menempel prosa percobaan demi percobaan.
**Tanpa akses live untuk mereproduksi, gerbang ini hanya desk check:
ia boleh menolak draf, tidak pernah meloloskannya.**Vonisnya
tertulis: siap kirim / perbaiki dulu dengan daftar persisnya / tolak
dengan sebabnya; draf yang ditolak tidak berangkat atas keyakinan
penulisnya.

### Taksonomi, confidence & batas cakupan di laporan (Laporan)
Laporan mencantumkan ID taksonomi yang relevan (SCSVS untuk smart contract, WSTG berversi untuk web, SOL-0XX bila venue memakainya) agar triager memetakan temuan tanpa menebak. Confidence persen dinyatakan terpisah dari severity — seberapa yakin mekanismenya nyata, bukan seberapa besar dampaknya. Bagian coverage-limits eksplisit: permukaan yang tidak diuji, asumsi yang belum dibuktikan, dan lead yang sudah terbantah (disproved leads) dicatat, bukan disembunyikan.
### Odds sebelum submit (Laporan/7)
Sebelum operator memutuskan submit, tiap kandidat disertai odds tertulis: probabilitas diterima dalam persen sebagai rentang, rentang payout realistis, dan faktor penahan yang menekan keduanya (keramaian, risiko duplikat, severity yang benar-benar dibayar, gerbang akun/fee). Kandidat diurutkan berdasar odds itu. Odds adalah alat urut dan bahan keputusan, bukan presisi: angka tunggal tanpa rentang dan faktor penahan adalah presisi palsu dan tidak ditulis.

**Valid% vs paid% + falsifikasi 6 gerbang .**Nyatakan valid% (diterima sah) dan paid% (uang benar cair) terpisah; paid% bukan potongan hadiah. Sebelum odds, kandidat melewati falsifikasi akhir enam gerbang — scope+perilaku dimaksud, bukti verbatim bukan status saja, kontrol vs uji A/B, batas+dampak, jebakan FP+aturan program, repro+redaksi+cek duplikat ulang — dengan vonis hanya REJECT/HOLD/PASS; satu akun ID swap adalah HOLD, keluaran scanner hanya lead. Log hipotesis per jalur: hipotesis, permukaan, uji, bukti, vonis, sumber duplikat dicek, bukti berikut yang dibutuhkan. Web3: cocokkan deployed-vs-repo sebelum gali dalam ; web/API: oracle otorisasi dan feature-first routing (/).


## Tutup ronde — Kirim & triase (aturan jam per platform)

- **Immunefi**: prioritas pelapor pertama — kirim begitu PoC berjalan;
  jangan menunggu draf sempurna.
- **Cantina**: penilaian netral terhadap waktu — poles sampai rapi itu
  gratis; yang dihukum adalah eskalasi tidak valid ($100) dan PoC absen
  untuk reputasi <80.
- **Sherlock**: sisihkan jendela eskalasi 48 jam pasca-kontes ke dalam
  rencana; severity mengabaikan likelihood — argumenkan dari angka
  kehilangan (bar >0,01% DAN >$10; kehilangan 0,01% yang bisa diulang
  tanpa batas dihitung 100%).
- Balas triase <1 hari kerja, ringkas, hanya bukti baru. Eskalasi hanya
  menang dengan bukti baru + kutipan kriteria verbatim + argumen
  distinctness root cause ("perbaikanmu tidak memperbaiki milikku");
  eskalasi kalah oleh memotong-motong definisi. Setelah resolved: ikut
  retest bila ditawarkan; arsipkan laporan + PoC ke dossier.

### Rute kirim & limit platform (Tutup ronde)
Sebelum laporan dikirim lewat email, verifikasi rute alamatnya hidup (MX ter-resolve dan domain sesuai program resmi) — laporan ke alamat mati adalah temuan hilang. Limit platform dihormati sebagai gerbang keras, misalnya PVR membatasi 25 laporan per 24 jam per reporter dan 5 per repo; antrean submit disusun mengikuti limit itu, bukan melawannya.
