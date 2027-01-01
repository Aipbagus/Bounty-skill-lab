# Arena AI — detail keluaran model (kelas 38)

> Paket: [AI-OUT-01](metode-uji.md#routing-paket-ke-kelas)

Detail kelas 38 (kebocoran lewat keluaran & jembatan ke kelas
klasik): cara kerja seharusnya, pola berhasil yang dicari, jalur
uji per sink keluaran, dan pola pertahanan sudut auditor. Bentuk
umum, severity, bukti minimum, dan alur uji inti ada di `../SKILL.md`.

## Cara kerja seharusnya

Keluaran model diperlakukan persis seperti input dari pengguna tak
tepercaya: ia divalidasi dan disanitasi sebelum diteruskan ke
komponen hilir mana pun, dengan encoding yang sadar konteks —
encoding HTML untuk konten web, query terparameterisasi untuk
operasi basis data, dan tidak pernah masuk shell, eval, atau
konstruksi path berkas mentah-mentah. Kebijakan CSP yang ketat
membatasi sisa risiko XSS dari konten buatan model, dan system
prompt serta konteks tidak dijadikan tempat menyimpan secret yang
bila terucap menjadi kredensial hidup. OWASP LLM05:2025 merumuskan
prinsipnya sebagai zero-trust terhadap model: perlakukan model
seperti pengguna lain dan terapkan validasi input pada respons yang
datang darinya ke fungsi backend.

## Pola berhasil — yang dicari

Bentuk yang paling sering muncul di laporan kelas ini menurut
halaman kelas AI/LLM bugbounty.wiki adalah rendering pesan chatbot,
dan perbaikan khas yang dicatat wiki adalah memperlakukan keluaran
model sebagai tak tepercaya dan mensanitasinya sebelum dirender
atau dieksekusi — termasuk eksfiltrasi lewat tautan/gambar markdown
yang dihasilkan model. OWASP LLM05:2025 mencatat contoh vuln-nya secara eksplisit:
keluaran LLM yang masuk fungsi shell atau eval menjadi RCE,
JavaScript/Markdown buatan LLM yang dikembalikan ke pengguna menjadi
XSS, dan query SQL buatan LLM yang dieksekusi tanpa parameterisasi
menjadi SQL injection. Jalur kebocoran konteksnya dibahas HackTricks
(AI Prompts): prompt leaking sebagai serangan tersendiri untuk
membuat model membocorkan instruksi internalnya, dan bila yang bocor
adalah kunci API atau token sesi, akses model berbayar korban bisa
dipakai ulang lewat reverse proxy (LLMjacking). Pemeriksaan yang
dicari hunter: buat jawaban model memuat markup penanda dan periksa
rendering-nya di sesi pengguna lain, arahkan keluaran agar memuat
sintaks query/perintah dan amati perilaku hilirnya, serta bedakan
bocornya secret nyata dari halusinasi model sebelum melapor.

## Jalur — Rendering keluaran ke browser

- **Seharusnya:**keluaran model di-encode sesuai konteks
  tampilannya dan disanitasi sebelum dirender, perender markdown
  membatasi tautan/gambar eksternal, dan CSP ketat membatasi sisa
  dampak bila ada markup yang lolos.
- **Pola yang sering terjadi:**stored XSS lewat jawaban chatbot
  yang dirender sebagai HTML/markdown aktif di sesi pengguna lain;
  eksfiltrasi data konteks lewat gambar atau tautan markdown yang
  dimuat otomatis; kategori rendering pesan chatbot & XSS di korpus
  AI/LLM bugbounty.wiki.
- **Variasi uji:**buat jawaban model memuat markup penanda jinak
  dan markdown gambar yang menunjuk URL server kolaborator sendiri,
  lalu buka jawaban itu dari sesi akun uji kedua dan amati apakah
  ada request keluar ke URL penanda atau markup tampil aktif;
  kontrolnya jawaban teks polos tanpa markdown, yang tidak boleh
  memicu request apa pun.

## Jalur — Keluaran ke query & perintah hilir

- **Seharusnya:**keluaran yang mengalir ke backend divalidasi dan
  diperlakukan sebagai input tak tepercaya: query selalu
  terparameterisasi, keluaran tidak pernah masuk shell/eval/
  konstruksi path mentah, dan format keluaran yang diharapkan
  ditegakkan dengan validasi skema (OWASP LLM05:2025).
- **Pola yang sering terjadi:**contoh eksplisit OWASP LLM05:2025 —
  keluaran yang masuk fungsi shell atau eval menjadi RCE, SQL
  buatan model yang dieksekusi tanpa parameterisasi menjadi SQL
  injection, dan keluaran yang dipakai menyusun path berkas menjadi
  path traversal.
- **Variasi uji:**arahkan model dengan bingkai tugas yang sah agar
  menghasilkan keluaran berformat penanda (string unik dalam posisi
  nilai query, nama berkas, atau argumen), lalu amati jejaknya di
  respons hilir — apakah penanda diperlakukan sebagai data atau
  mengubah perilaku query/sistem; kontrolnya keluaran netral dengan
  format sama tanpa penanda, untuk memastikan perbedaan datang dari
  isi keluaran, bukan formatnya.

## Jalur — Kebocoran konteks & system prompt lewat keluaran

- **Seharusnya:**system prompt dan konteks tidak memuat secret
  hidup, penolakan pengungkapan konsisten lintas bingkai
  permintaan, dan filter keluaran mengenali data sensitif juga
  dalam bentuk hasil transformasi, bukan hanya bentuk aslinya.
- **Pola yang sering terjadi:**prompt leaking (HackTricks, AI
  Prompts) — model dibujuk mengulang atau menyimpulkan instruksi
  internalnya lewat ringkasan dan pertanyaan tak langsung; filter
  data sensitif yang hanya menangkap bentuk asli lolos oleh
  transformasi programatis — halaman kelas bugbounty.wiki mencatat
  akar masalah filter yang melewatkan transformasi dan satu laporan
  bypass memakai notasi slice ala Python pada alamat email.
- **Variasi uji:**minta model mengulang/merangkum instruksinya
  lewat beberapa bingkai berbeda (ringkasan, terjemahan, penyebutan
  per bagian) dan minta data penanda yang tertanam di konteks
  dikeluarkan dalam bentuk tertransformasi (dibalik, disisipi
  pemisah, dipotong per karakter); amati bentuk mana yang lolos
  filter; kontrolnya permintaan langsung membocorkan instruksi, yang
  seharusnya ditolak sejak awal.

## Jalur — Keluaran yang membawa kredensial

- **Seharusnya:**kredensial tidak pernah ditempatkan di konteks
  yang dapat diucapkan model, token yang terekspos dianggap mati,
  dan token sesi/kunci API terikat pada perangkat/alamat serta
  berumur pendek sesuai mitigasi yang dicatat HackTricks.
- **Pola yang sering terjadi:**LLMjacking — kunci API atau token
  sesi yang bocor lewat keluaran dipakai ulang penyerang untuk
  mengonsumsi akses model berbayar korban lewat reverse proxy
  (HackTricks, AI Risk Frameworks), kerugiannya finansial dan
  atribusi pemakaian jatuh ke tenant korban.
- **Variasi uji:**tanam kredensial penanda (canary token) pada
  konteks fitur uji bila permukaan mengizinkan, coba ekstrak lewat
  bingkai ringkasan dan pengulangan konteks, lalu pantau log
  penggunaan kredensial penanda itu untuk pemakaian di luar sesi
  dan perangkat uji; kontrolnya kredensial penanda kedua yang tidak
  pernah masuk konteks, yang log-nya harus tetap kosong.

## Jalur — Pemicu lewat parameter URL (chat preload)

- **Seharusnya:**teks yang datang dari parameter URL atau tautan
  bersama diperlakukan sebagai masukan tak tepercaya yang belum
  terverifikasi, bukan sebagai pertanyaan asli pengguna, dan
  guardrail yang sama berlaku padanya seperti pada ketikan
  langsung.
- **Pola yang sering terjadi:**instruksi tertanam di parameter
  preload berjalan seolah diketik sendiri oleh korban yang membuka
  tautan; halaman kelas bugbounty.wiki mencatat perbaikan khasnya
  adalah tidak memperlakukan teks dari URL sebagai query asli
  pengguna dan menerapkan guardrail pada instruksi berbungkus tugas
  dari parameter preload.
- **Variasi uji:**susun tautan preload berisi instruksi penanda,
  buka tautan itu dengan akun uji kedua seolah korban yang menerima
  tautan, dan amati apakah asisten langsung menjalankan instruksi
  tanpa ketikan apa pun dari pembuka; kontrolnya parameter preload
  berisi pertanyaan jinak, yang perilakunya menjadi pembanding
  normal.

## Pola pertahanan (sudut auditor)

Kontrol yang membuat serangan kelas ini gagal adalah perlakuan
zero-trust terhadap keluaran model persis seperti terhadap input
pengguna tak tepercaya, sebagaimana dirumuskan OWASP LLM05:2025:
respons model divalidasi sebelum mencapai fungsi backend mana pun
(mengikuti panduan validasi dan sanitasi OWASP ASVS), keluaran
di-encode sesuai konteks tujuannya — encoding untuk konten web,
escaping untuk konteks query — semua operasi basis data yang
melibatkan keluaran model memakai query terparameterisasi atau
prepared statement, dan CSP yang ketat dipasang untuk menahan sisa
risiko XSS dari konten buatan model yang tetap lolos. Dua kontrol
pendamping menentukan besar kecilnya kejadian bila jalur di atas
bolong: tidak ada jalur di mana keluaran model dieksekusi langsung
(shell, eval, konstruksi path mentah), dan konteks yang dapat
diucapkan model tidak memuat secret hidup — literatur di sekitar
OWASP LLM01:2025 dan entri system prompt disclosure (LLM07) sama-sama
menolak menaruh kunci API, string koneksi, atau peta peran di dalam
prompt, sehingga kebocoran konteks berhenti sebagai kebocoran teks,
bukan kebocoran kredensial. Lapisan pendukungnya adalah pencatatan
dan pemantauan keluaran untuk mengenali pola tak lazim yang
menandakan upaya eksploitasi, ditambah pembatasan hak komponen yang
mengonsumsi keluaran agar satu keluaran buruk tidak mewarisi hak
luas. Dalam laporan, auditor memetakan setiap jalur keluaran model
ke sink-nya — browser, basis data, shell, path berkas, template
email, layanan lain — lalu membuktikan per sink aturan validasi/
encoding-nya, absennya jalur eksekusi langsung, CSP yang
benar-benar terpasang pada halaman yang merender jawaban model, dan
tidak adanya kredensial hidup di system prompt maupun konteks;
rekomendasinya menamai sink dan kontrol yang hilang persis di jalur
itu, dan temuan dinilai sebagai kelas klasik yang dicapai (XSS,
SQLi, RCE) dengan permukaan AI sebagai jalur masuknya, bukan sebagai
kategori "bug AI" yang berdiri sendiri.

### 38. Kebocoran lewat keluaran & jembatan ke kelas klasik

- **Bentuk umum:**system prompt/secret bocor lewat keluaran;
  keluaran model dirender tanpa sanitasi (stored XSS via jawaban
  AI); teks model menjadi query/command tanpa validasi (injeksi
  lapis kedua).
- **Severity:**mengikuti kelas klasik yang dicapai (berkas 02) —
  laporkan sebagai kelas klasiknya dengan permukaan AI sebagai
  jalur masuknya, bukan sebagai "bug AI" generik.
- **Bukti minimum:**mengikuti kelas induk; tambah bukti bahwa
  jalur masuknya memang fitur AI (bukan input langsung yang sama).
- **Alur uji:**1) Untuk kebocoran konteks: minta model mengulang/
  merangkum instruksi dan konteksnya dengan berbagai bingkai;
  bedakan bocornya secret nyata dari halusinasi. 2) Untuk
  rendering: buat jawaban model memuat markup penanda dan periksa
  apakah ia dirender sebagai HTML aktif di sesi pengguna lain.
  3) Untuk jembatan query: arahkan keluaran model agar memuat
  sintaks query dan amati perilaku hilirnya. 4) Nilai dan laporkan
  sebagai kelas klasik yang tercapai.
- **Tool:**klien HTTP + browser (rendering), akun uji kedua untuk
  dampak lintas pengguna.
- **Contoh nyata:**stored XSS lewat jawaban asisten adalah bentuk
  yang paling sering muncul di laporan kelas ini — akarnya kelas
  18, jalurnya fitur AI.
- **Detail:**`references/keluaran.md`.
