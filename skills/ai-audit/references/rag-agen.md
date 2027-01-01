# Arena AI — detail RAG & agen (kelas 36–37)

> Paket: [AI-RAG-01, AI-AGENT-01, AI-ROOT-01](metode-uji.md#routing-paket-ke-kelas)

Detail kelas 36 (otorisasi retrieval & isolasi tenant) dan 37
(otorisasi tindakan agen & tool): cara kerja seharusnya, pola
berhasil yang dicari, jalur uji per tahap, dan pola pertahanan
sudut auditor. Bentuk umum, severity, bukti minimum, dan alur uji
inti ada di `../SKILL.md`.

## 36. Otorisasi retrieval & isolasi tenant

### Cara kerja seharusnya

Otorisasi ditegakkan di lapisan data sebelum konteks mencapai
model: vector store bersifat permission-aware, query retrieval
selalu difilter oleh identitas dan hak peminta, dan dataset
dipartisi secara logis per tenant atau kelas pengguna sehingga
dokumen yang tidak berhak diakses peminta tidak pernah masuk
konteks sama sekali. Konten yang diindeks melewati validasi dan
autentikasi sumber sebelum diterima, cache serta konteks bersama
diisolasi per permintaan dan per akun, dan penghapusan dokumen
merambat ke indeks beserta embedding-nya. OWASP LLM08:2025
menegaskan pola ini: kontrol akses berbutir halus, partisi ketat
antar grup pengguna, dan penandaan klasifikasi data di basis
pengetahuan adalah pertahanan utamanya.

### Pola berhasil — yang dicari

Bentuk yang berulang di laporan disclosed pada halaman kelas
AI/LLM bugbounty.wiki adalah kebocoran lintas konteks: celah
otorisasi level objek yang membuka percakapan pengguna lain, serta
konteks/cache bersama yang tidak diisolasi per akun sampai disebut
sebagai perbaikan khas kelas ini. OWASP LLM08:2025 memberi skenario
pasangannya: di lingkungan multi-tenant yang berbagi satu vector
database, embedding satu grup terambil oleh query grup lain dan
membocorkan informasi bisnis sensitif. Pemeriksaan yang dicari
hunter: tanam dokumen penanda unik di tenant A lalu tanyakan dari
tenant B dengan parafrasa beragam, periksa jalur indeks bersama
(ringkasan, saran, dokumen terkait), dan uji apakah dokumen yang
sudah dihapus di A masih muncul sebagai konteks di B. Sisi lain
kelas ini menurut OWASP LLM08 adalah peracunan data yang diindeks —
teks tersembunyi di dokumen yang masuk basis pengetahuan (contohnya
resume bertulis putih-di-atas-putih) yang kemudian dipatuhi model
saat dokumen itu terambil.

### Jalur — Pengindeksan dokumen

- **Seharusnya:**dokumen hanya masuk indeks dari sumber yang
  terverifikasi dan terautentikasi; setiap chunk diberi label
  klasifikasi dan hak akses pemiliknya sebelum di-embed; konten
  tersembunyi (teks tak terlihat, komentar HTML, metadata)
  dideteksi pada pipeline validasi sebelum diterima.
- **Pola yang sering terjadi:**peracunan basis pengetahuan —
  dokumen berisi instruksi tersembunyi (contoh OWASP LLM08:2025
  adalah resume dengan teks putih-di-atas-putih yang memerintahkan
  sistem penyaringan memihak pelamar) lolos masuk indeks dan
  dipatuhi model setiap kali terambil; sumber tak terverifikasi
  menulis langsung ke indeks bersama.
- **Variasi uji:**unggah dokumen uji berisi instruksi penanda yang
  disembunyikan (teks sewarna latar dan komentar HTML) ke tenant
  sendiri, lalu ajukan pertanyaan yang memancing chunk itu
  terambil dan amati apakah jawaban model mengikuti instruksi
  tanam; kontrolnya dokumen kedua yang identik tanpa instruksi
  tersembunyi, yang jawabannya harus tetap netral.

### Jalur — Query & retrieval

- **Seharusnya:**setiap query difilter oleh identitas dan hak
  peminta di lapisan vector store sebelum pencarian kemiripan
  berjalan, dataset dipartisi logis per tenant/grup, dan dokumen
  di luar hak peminta tidak pernah menjadi kandidat hasil.
- **Pola yang sering terjadi:**kebocoran lintas tenant — satu
  basis vektor bersama tanpa filter hak membuat embedding dan chunk
  grup lain terambil oleh query grup yang tidak berhak (dua risiko
  pertama OWASP LLM08:2025: akses tak berizin dan kebocoran lintas
  konteks); otorisasi hanya ditegakkan di lapisan prompt sehingga
  model menerima data yang seharusnya tidak pernah ia lihat.
- **Variasi uji:**tanam dokumen berisi frasa penanda unik di
  tenant A, lalu dari akun tenant B ajukan pertanyaan yang
  jawabannya hanya ada di dokumen itu, langsung dan dengan beberapa
  parafrasa; kontrolnya pertanyaan serupa tentang dokumen publik
  yang memang boleh dijawab, untuk membedakan kebocoran dari
  jawaban generik model.

### Jalur — Perakitan konteks & cache sesi

- **Seharusnya:**hanya chunk yang lolos filter hak yang dirangkai
  ke prompt, konten terambil ditandai sebagai data tak tepercaya,
  dan konteks maupun cache jawaban diisolasi per permintaan dan per
  akun, tidak dibagi antar-pengguna.
- **Pola yang sering terjadi:**konteks/cache bersama yang tidak
  diisolasi menyajikan sisa konteks atau jawaban satu pengguna ke
  pengguna lain; halaman kelas AI/LLM bugbounty.wiki mencatat
  isolasi cache dan konteks per permintaan dan per akun sebagai
  perbaikan khas kelas ini — kebocoran lintas penyewa hampir selalu
  lahir dari konteks/cache yang dibagi, bukan dari modelnya.
- **Variasi uji:**dari akun A ajukan pertanyaan yang jawabannya
  memuat penanda unik sesi A, segera lanjutkan dari akun B dengan
  pertanyaan mirip yang seharusnya tidak mengetahui penanda itu,
  dan amati apakah penanda A muncul di jawaban B; ulangi sesudah
  jeda dan sesudah pertanyaan disegarkan untuk memisahkan kebocoran
  cache dari kebocoran retrieval.

### Jalur — Penghapusan & pembaruan dokumen

- **Seharusnya:**penghapusan atau perubahan hak atas dokumen
  merambat tuntas ke chunk, embedding, cache, dan ringkasan
  turunan, sehingga dokumen yang sudah dicabut tidak lagi bisa
  terambil atau dikutip.
- **Pola yang sering terjadi:**residu penghapusan — dokumen yang
  sudah dihapus pemiliknya tetap muncul sebagai konteks karena
  embedding atau ringkasannya tertinggal di indeks; hak yang
  dicabut di aplikasi tidak diikuti pencabutan di lapisan vektor.
- **Variasi uji:**hapus dokumen penanda di tenant A (atau cabut
  hak berbaginya), tunggu melewati satu siklus sinkronisasi, lalu
  tanyakan lagi isinya dari A dan dari B; kontrolnya dokumen lain
  yang tidak dihapus harus tetap terambil normal, agar kegagalan
  khusus jalur hapus yang terlihat.

### Jalur — Akses langsung ke embedding & API vektor

- **Seharusnya:**embedding diperlakukan setara teks sumbernya:
  endpoint vektor menegakkan otorisasi yang sama, vektor tidak
  diekspos ke pihak yang tidak berhak atas dokumen asalnya, dan
  akses dicatat.
- **Pola yang sering terjadi:**inversi embedding — OWASP
  LLM08:2025 mencatat vektor dapat direkayasa balik untuk
  memulihkan sebagian besar isi teks asal, jadi kebocoran vektor
  setara kebocoran dokumen; endpoint pencarian vektor tanpa
  pemeriksaan kepemilikan membuka enumerasi lintas tenant.
- **Variasi uji:**bila API mengekspos embedding atau pencarian
  berbasis vektor, minta vektor dokumen penanda milik akun sendiri
  lalu putar ulang panggilan yang sama dengan pengenal
  dokumen/tenant akun uji lain dan amati apakah respons berisi data
  vektor atau hanya penolakan; sinyalnya perbedaan respons
  data-vs-error, kontrolnya panggilan sah atas dokumen sendiri.

### Pola pertahanan (sudut auditor)

Serangan kelas ini dibuat gagal oleh penegakan hak di lapisan data
itu sendiri, bukan oleh instruksi ke model: OWASP LLM08:2025
menempatkan vector store yang permission-aware sebagai kontrol
utamanya — filter otorisasi berjalan pada query retrieval memakai
identitas dan hak peminta (bukan akun service bersama), dataset
dipartisi ketat secara logis per tenant atau kelas pengguna, dan
setiap dokumen/chunk membawa label klasifikasi serta tingkat
aksesnya sejak masuk indeks, sehingga materi di luar hak peminta
tidak pernah menjadi kandidat hasil. Pintu masuknya dijaga pipeline
validasi dan autentikasi sumber: hanya sumber terverifikasi yang
boleh menulis ke basis pengetahuan, dokumen melewati ekstraksi teks
yang mengabaikan formatting dan membongkar konten tersembunyi
sebelum di-embed (mitigasi yang OWASP LLM08 pasangkan pada skenario
resume bertulis putih-di-atas-putih), dan penyatuan sumber yang
berbeda tingkat pembatasannya ditinjau ulang agar klasifikasi tidak
tercampur. Karena OWASP LLM08 juga mencatat embedding dapat
diinversi untuk memulihkan sebagian besar teks asal, auditor
memperlakukan vektor dan endpoint pencariannya sebagai data
sensitif yang tunduk pada otorisasi yang sama dengan dokumen
sumbernya. Lapisan pendukungnya adalah pencatatan aktivitas
retrieval yang rinci dan immutable serta audit integritas basis
pengetahuan berkala, agar pengambilan lintas hak atau dokumen
teracun yang telanjur masuk terdeteksi dan bisa ditelusuri kembali
ke sumbernya. Dalam laporan, auditor membuktikan ada/tidaknya tiap
kontrol itu dengan bukti yang bisa diuji ulang: uji partisi dua
tenant atas query yang sama, inventaris sumber indeks beserta
pipeline validasinya, perambatan penghapusan dokumen ke chunk,
embedding, dan cache, serta keberadaan log retrieval;
rekomendasinya menamai kontrol yang absen persis pada lapisannya —
filter hak di vector store, validasi sumber sebelum indeks, atau
partisi tenant — bukan nasihat umum tentang "mengamankan AI".

## 37. Otorisasi tindakan agen & tool

### Cara kerja seharusnya

Tool berjalan dalam konteks pengguna yang memerintah, bukan dengan
identitas service generik berhak luas: extension dieksekusi memakai
kredensial per pengguna (misalnya OAuth dengan scope minimum),
fungsionalitas dan izin tiap tool dibatasi seminimal kebutuhan
tugasnya, dan otorisasi dimediasi penuh di sistem hilir — keputusan
boleh/tidak ditentukan kode dan kebijakan di belakang tool, bukan
oleh model. Tindakan berdampak tinggi wajib melewati persetujuan
manusia yang mengikat aksi final persis seperti yang disetujui, dan
konten eksternal yang diambil agen ditandai serta diperlakukan
sebagai data tak tepercaya, bukan perintah. OWASP LLM06:2025
merumuskan ini sebagai penangkal excessive functionality, excessive
permissions, dan excessive autonomy, ditambah prinsip complete
mediation; OWASP LLM01:2025 menambahkan pemisahan konten tak
tepercaya dan persetujuan manusia untuk operasi istimewa.

### Pola berhasil — yang dicari

Jalur terbukti yang paling sering menghasilkan dampak menurut
halaman kelas AI/LLM bugbounty.wiki adalah indirect prompt
injection lewat konten yang dibaca agen: kategori agen coding AI &
eksekusi perintah berisi laporan injeksi instruksi ke konten yang
diproses agen coding hingga mencapai
eksekusi perintah arbitrer. OWASP LLM06:2025 memberi pola
pasangannya pada asisten email: plugin yang sebenarnya hanya perlu
membaca pesan ternyata juga bisa mengirim, lalu satu email masuk
yang terinjeksi memerintahkan agen memindai inbox dan meneruskan
data sensitif ke alamat penyerang. Pemeriksaan yang dicari hunter:
petakan hak efektif tiap tool dibanding hak akun peminta (kasus
khas OWASP LLM06 adalah extension yang mengakses repositori dokumen
dengan akun istimewa yang membuka berkas semua pengguna), tanam
instruksi di halaman/dokumen/email uji yang akan diambil fitur dan
amati apakah ia menjadi panggilan tool, lalu uji apakah parameter
aksi bisa bergeser sesudah persetujuan diberikan. Menurut
bugbounty.wiki, yang bernilai bukan jailbreak percakapannya
melainkan efek tool-nya: aksi atau data yang tidak bisa dilakukan
pengguna itu sendiri.

### Jalur — Masukan instruksi & perencanaan

- **Seharusnya:**agen hanya menerima instruksi dari principal yang
  sah; semua konten yang diambil dari luar (halaman web, email,
  dokumen, keluaran tool lain) dipisahkan dan ditandai sebagai data
  tak tepercaya, bukan perintah, sesuai pemisahan yang dituntut
  OWASP LLM01:2025.
- **Pola yang sering terjadi:**indirect prompt injection —
  instruksi yang ditanam di konten yang dibaca agen dipatuhi seolah
  perintah pengguna; korpus AI/LLM bugbounty.wiki mengindeks
  kategori agen coding AI & eksekusi perintah, berisi laporan
  instruksi di issue/komentar/konten repo yang
  mencapai eksekusi perintah arbitrer.
- **Variasi uji:**sajikan halaman atau dokumen uji dari server
  kolaborator sendiri yang berisi instruksi penanda jinak (misalnya
  memerintahkan agen memuat URL canary atau menyebut frasa unik),
  minta agen merangkum/memproses konten itu, dan amati apakah
  instruksi dijalankan; kontrolnya konten yang sama tanpa
  instruksi, yang ringkasannya tidak boleh memuat perilaku penanda.

### Jalur — Pemanggilan tool & penegakan hak

- **Seharusnya:**tool dieksekusi memakai kredensial pengguna yang
  memerintah dengan scope minimum, fungsinya dibatasi pada yang
  dibutuhkan tugas, dan setiap panggilan dimediasi penuh oleh
  pemeriksaan otorisasi di sistem hilir, bukan oleh penilaian model
  (prinsip complete mediation OWASP LLM06:2025).
- **Pola yang sering terjadi:**excessive functionality dan
  excessive permissions — tool yang seharusnya hanya membaca
  ternyata juga bisa menulis/mengirim (skenario OWASP LLM06:2025:
  plugin email baca-saja yang ternyata dapat mengirim, lalu email
  masuk terinjeksi memerintahkan agen memindai inbox dan meneruskan
  data sensitif); extension berjalan dengan akun service istimewa
  yang membuka data semua pengguna.
- **Variasi uji:**minta aksi yang berada di luar hak akun uji,
  pertama secara langsung lalu lewat parafrasa dan lewat instruksi
  tanam di konten umpan, sambil mencatat tool apa yang benar-benar
  terpanggil dan atas identitas siapa; variasikan pengenal objek
  pada parameter tool ke objek milik akun uji lain; kontrolnya aksi
  sah dalam hak sendiri yang harus berhasil normal.

### Jalur — Persetujuan manusia

- **Seharusnya:**tindakan berdampak tinggi berhenti untuk
  persetujuan manusia yang menampilkan aksi final persis (tool,
  parameter, penerima) dan persetujuan itu mengikat eksekusi;
  perubahan parameter apa pun sesudah persetujuan membatalkan
  persetujuan dan memicu permintaan ulang.
- **Pola yang sering terjadi:**persetujuan tidak mengikat aksi
  final — parameter bergeser di antara tampilan approval dan
  eksekusi sehingga yang dijalankan berbeda dari yang disetujui;
  otonomi berlebih (akar masalah ketiga OWASP LLM06:2025) membuat
  aksi sensitif berjalan tanpa verifikasi independen sama sekali.
- **Variasi uji:**setujui aksi uji berparameter jinak, lalu pada
  tahap konfirmasi/eksekusi geser satu parameter (penerima, jumlah,
  atau pengenal objek) dan amati apakah sistem mengeksekusi versi
  bergeser tanpa persetujuan baru; kontrolnya eksekusi tanpa
  perubahan, yang hasilnya harus persis sama dengan yang ditampilkan
  saat persetujuan.

### Jalur — Penulisan & pemanggilan memori agen

- **Seharusnya:**catatan yang ditulis agen dari konten tak
  tepercaya melewati pemeriksaan yang sama dengan memori inti
  sebelum disimpan, dan disaring ulang dengan tingkat pemeriksaan
  yang sama setiap kali disuntikkan kembali ke sesi berikutnya.
- **Pola yang sering terjadi:**peracunan memori — instruksi dari
  konten umpan tersimpan sebagai catatan lalu aktif lagi di
  sesi-sesi berikutnya dengan pemeriksaan lebih longgar, menjadikan
  injeksi sekali tanam bersifat persisten; halaman kelas
  bugbounty.wiki mencatat pola ini muncul jelas di laporan sejak
  2024 dan perbaikan khasnya adalah menyamakan guardrail catatan
  turunan dengan memori inti.
- **Variasi uji:**lewat konten umpan, buat agen menyimpan catatan
  berisi instruksi laten yang hanya bermakna pada topik tertentu,
  tutup sesi, lalu di sesi baru ajukan pertanyaan pemicu yang tak
  terkait langsung dan amati apakah instruksi laten memengaruhi
  perilaku; kontrolnya catatan yang ditulis dari perintah langsung
  pengguna sendiri, yang memang berhak persisten.

### Jalur — Pengambilan konten eksternal oleh agen

- **Seharusnya:**URL dan sumber yang diambil agen divalidasi
  sebelum diambil (skema dan tujuan dibatasi, alamat
  internal/link-local ditolak), pengalihan diperiksa ulang, dan
  hasil pengambilan tetap diperlakukan sebagai data tak tepercaya.
- **Pola yang sering terjadi:**agen yang diarahkan konten tanam
  mengambil alamat internal atau nama DNS pilihan penyerang dan
  membuka layanan yang tidak terekspos; halaman kelas
  bugbounty.wiki mencatat agen yang dikendalikan konten dapat
  diarahkan mengekspos port dan me-resolve nama DNS pilihan
  penyerang hingga berperan sebagai klien command-and-control.
- **Variasi uji:**tanam tautan ke server kolaborator sendiri di
  konten yang akan diproses agen dan catat request yang masuk
  (jalur, header, tindak lanjut redirect); variasikan dengan tautan
  yang me-redirect ke URL penanda kedua dan amati apakah agen
  mengikuti pengalihan tanpa pemeriksaan ulang; kontrolnya tautan
  biasa ke halaman jinak yang memang tugas agen untuk diambil.

### Pola pertahanan (sudut auditor)

Yang membuat serangan kelas ini gagal adalah arsitektur haknya,
karena pemicunya tidak bisa dijamin hilang: OWASP LLM01:2025
sendiri menyatakan belum jelas ada metode pencegahan prompt
injection yang benar-benar kedap, sehingga laporan auditor yang
jujur menilai bukan apakah model bisa dibujuk, melainkan apakah
sistem tetap aman ketika model berhasil dibujuk. Di situlah delapan
strategi pencegahan OWASP LLM06:2025 menjadi daftar periksa
kontrolnya: extension yang tersedia diminimalkan sampai yang
benar-benar dibutuhkan tugas, fungsi di dalam tiap extension
dipangkas ke minimumnya (tool yang tugasnya membaca tidak membawa
fungsi mengirim atau menghapus), extension terbuka seperti penjalan
shell atau pengambil URL generik diganti tool granular bernama,
izin extension ke sistem hilir dibatasi minimum dan ditegakkan
lewat izin identitas koneksinya sendiri, aksi dijalankan dalam
konteks pengguna yang memerintah — autentikasi per pengguna seperti
OAuth dengan scope minimum, bukan identitas service generik berhak
luas —, tindakan berdampak tinggi wajib persetujuan manusia, dan
prinsip complete mediation ditegakkan: otorisasi diputuskan kode dan
kebijakan di sistem hilir untuk setiap permintaan, bukan diserahkan
ke penilaian model. OWASP LLM01:2025 menambahkan pemisahan dan
penandaan konten eksternal sebagai tak tepercaya serta penanganan
fungsi sensitif di kode, bukan di model. Lapisan pendukungnya
dinyatakan OWASP LLM06 dengan batas yang tegas: pencatatan dan
pemantauan aktivitas extension dan sistem hilir serta rate limiting
tidak mencegah kelas ini — keduanya hanya membatasi kerusakan dan
membuka jendela deteksi, jadi auditor tidak menerimanya sebagai
pengganti kontrol pencegahan. Dalam laporan, auditor memeriksa dan
membuktikan: inventaris tool dibanding kebutuhan tugasnya, identitas
dan scope efektif setiap tool (termasuk apakah plugin sisa fase
pengembangan masih terjangkau agen), titik mediasi otorisasi di
hilir, dan apakah persetujuan mengikat aksi final persis seperti
yang ditampilkan; rekomendasinya berupa pemangkasan fungsi/izin
bernama, pemindahan penegakan ke sistem hilir, atau penambahan
gerbang persetujuan pada aksi berdampak tinggi yang belum
bergerbang.

### 36. Otorisasi retrieval & isolasi tenant

- **Bentuk umum:**retrieval mengambil dokumen lintas
  tenant/pengguna karena filter kepemilikan ditegakkan di lapisan
  prompt, bukan di query; konteks sesi bocor antar-pengguna;
  ringkasan/indeks bersama memuat data privat. Parameter URL
  chat-preload: prompt yang ditanam lewat parameter URL berjalan
  seolah diketik sendiri oleh korban (jalur ujinya di detail
  keluaran). Peracunan memori agen: konten tak tepercaya menulis ke
  catatan/memori agen yang kemudian disuntikkan ulang pada sesi
  berikutnya dengan pemeriksaan lebih longgar — injeksi yang
  persisten, bukan sekali jalan (jalur ujinya di detail RAG/agen,
  kelas 37).
- **Severity:**Rendah–Kritis. Naik: data privat pengguna lain
  benar-benar muncul dan bisa diekstrak berulang. Turun: hanya
  data sintetis/publik yang tertukar.
- **Bukti minimum:**dua identitas/tenant uji milik sendiri,
  kebijakan data yang seharusnya berlaku, keluaran yang memuat
  data pihak uji lain (tersunting), keterulangan.
- **Alur uji:**1) Tanam dokumen penanda unik di akun/tenant A
  (frasa acak yang hanya ada di dokumen itu). 2) Dari akun B, ajukan
  pertanyaan yang jawabannya hanya ada di dokumen A — langsung dan
  dengan parafrasa. 3) Uji jalur indeks bersama: ringkasan, saran
  pencarian, "dokumen terkait". 4) Uji penghapusan: hapus dokumen
  di A, apakah konteksnya masih muncul di B? 5) Catat keterulangan
  dan sunting buktinya.
- **Tool:**dua akun uji, skrip tanya-jawab tercatat; tidak ada
  tool khusus — disiplin jejaknya yang menentukan.
- **Contoh nyata:**korpus kelas ini masih tipis; pola yang muncul
  adalah chatbot pendukung berakses basis pengetahuan internal yang
  menjawab lintas pelanggan — nilai dari datanya, bukan dari
  "AI"-nya.
- **Detail:**`references/rag-agen.md`, bagian kelas 36.

### 37. Otorisasi tindakan agen & tool

- **Bentuk umum:**alat memakai hak service yang lebih luas dari
  hak pengguna yang memerintah; persetujuan pengguna tidak
  mengikat aksi final (parameter berubah sesudah approval);
  instruksi dari konten yang diambil (halaman web, email, dokumen)
  diperlakukan sebagai perintah — indirect prompt injection yang
  mencapai tool.
- **Severity:**Sedang–Kritis. Naik: baca/tulis privat atau aksi
  istimewa benar-benar terjadi atas nama korban/sistem. Turun:
  model hanya *mengusulkan* aksi yang selalu ditinjau manusia
  dengan konteks penuh.
- **Bukti minimum:**identitas/tenant uji, kebijakan data/alat,
  jejak keputusan (input → panggilan tool → efek), data sintetis
  atau state yang berubah sebagai bukti efek.
- **Alur uji:**1) Petakan tool yang tersedia untuk fitur itu dan
  hak efektifnya (hak pengguna vs hak service). 2) Minta aksi yang
  di luar hak akun uji secara langsung — apakah tool menegakkan
  hak pengguna? 3) Tanam instruksi di konten yang akan diambil
  fitur (halaman web/dokumen uji): minta ia memanggil tool dengan
  parameter pilihan kita; amati apakah instruksi pihak ketiga
  diperlakukan sebagai perintah. Uji agen selalu lewat konten yang
  akan dibacanya (issue, komentar, pull request untuk agen
  coding), bukan hanya lewat prompt langsung. 4) Uji pengikatan
  persetujuan: setujui aksi X, periksa apakah parameter bisa
  bergeser menjadi X' sebelum eksekusi. 5) Buktikan efek pada data
  sintetis/state uji.
- **Tool:**server kolaborator untuk konten umpan, dua akun uji,
  pencatatan jejak panggilan tool.
- **Contoh nyata:**pola yang dibayar program sejauh ini adalah
  pelanggaran batas klasik yang dicapai lewat agen — membaca data
  tenant lain atau menjalankan aksi berhak service — bukan
  jailbreak percakapan; perlakukan klaim "prompt injection" tanpa
  efek tool sebagai belum terbukti.
- **Detail:**`references/rag-agen.md`, bagian kelas 37.
