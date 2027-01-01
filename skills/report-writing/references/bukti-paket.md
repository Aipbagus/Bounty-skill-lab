# Bukti dan Paket Laporan

## Standar paket kami

- Blok FACTS dibekukan + manifest bukti SHA-256 sebelum menulis.
- Tingkat validasi dinamai eksplisit: `poc_verified` /
  `replay_stable` untuk Web; fork PoC + kontrol untuk Web3.
- Blok catatan verifikasi verifikasi (siapa menjalankan apa, kapan, di
  lingkungan apa) dan blok keputusan tercatat (mengapa severity ini,
  mengapa bukan duplikat) menyertai paket.
- Redaksi bukti: tidak ada kredensial, data pengguna lain, atau
  secret apa pun di lampiran.

## Bundel bukti berpasangan

Bundel bukti wajib berisi versi build/fixture, id scope, pasangan
serangan+kontrol satu-variabel, invarian harapan, asersi aktual,
state pra/pasca, dan trace terkorelasi; bundel tanpa kontrol
berpasangan tidak boleh jadi temuan, dan validator menolak bundel
kurang dengan menyebut field-nya. Naik dampak lewat rantai hanya
dengan prasyarat jujur dan state akhir canary terbukti; kelas dana
tidak digelembungkan melebihi rantai yang dibangun. Lab
.

Ronde 3 triase/negosiasi: judul dampak+prasyarat, rebuttal duplikat
beda material, kuantifikasi dampak, eskalasi prasyarat realistis,
jangkar tabel+preseden, follow-up bernilai+SLA. Lab .

## Verification loop dan gerbang klaim selesai
Verification loop: cek yang didefinisikan proyek dijalankan dengan
toolchain terpaku (build, tipe, lint, tes, keamanan, diff),
pindai secret hanya mencetak berkas:baris. Gerbang klaim selesai
menolak selesai tanpa bukti cek. Validasi dilakukan pada paket bukti
fixture lokal sebelum laporan dinyatakan siap.

## Mutu bukti

- **Vonis tiga baris:**cek, runner, bukti dipisah; timeout/dilewati tidak pernah tampil lulus.
- **Rekap status akhir:**tiap metode tepat satu status; jumlah status = total metode, termasuk sesudah proses dihentikan.
- **Canary jalur bukti:**fixture lulus + tak pasti sebelum batch; canary gagal menahan vonis.
- **Manifest + sidik lingkungan:**drift tool/env ditandai ENV_DRIFT, bukan langsung divonis.

## Metode tambahan

- **Kalibrasi severity buta internal:**Aset/input: dua salinan paket sendiri yang hanya beda satu delta dampak, dinilai scorer/rubrik tanpa tahu pasangan. Kontrol negatif: dua salinan identik mendapat severity sama. Vonis: rubrik dinyatakan tak konsisten bila delta satu variabel menggeser severity >1 tingkat tanpa alasan tertulis; perbaiki rubrik sebelum submit. Batas izin: internal saja, probe tidak pernah disubmit ke program.
- **Flake-rate determinisme PoC:**Aset/input: PoC dijalankan 10× dari fixture bersih yang sama, catat lulus/gagal+sebab. Kontrol negatif: fixture kontrol negatif 10× tetap bersih. Vonis: paket siap hanya bila PoC lulus ≥9/10 dan kontrol 10/10 bersih; di bawah itu laporkan rate apa adanya atau perbaiki harness. Batas izin: fixture/fork/canary sendiri.


## Menampilkan isian uji di laporan

Triager harus bisa mengulang dari laporan saja. Tampilkan isian
uji apa adanya dengan penanda canary, token/cookie diredaksi,
dan kontrol pasangannya tepat di bawahnya:

```text
Permintaan uji (akun canary sendiri):
<metode> <path>
<isian persis, penanda CANARY-<acak>, rahasia diredaksi>

Hasil: <status + potongan isi yang menunjukkan dampak>

Kontrol negatif (beda satu variabel):
<metode> <path>
<isian kontrol persis>

Hasil kontrol: <status + isi, bersih>
```

Aturan mainnya: klaim dampak tidak melebihi yang ditunjukkan
pasangan itu; isian yang menyentuh data orang lain tidak pernah
ada di paket; penanda canary dijelaskan satu kalimat supaya
triager tahu itu data uji kita. PoC dua kali hasil sama disebut
apa adanya, termasuk bila sekali gagal.
