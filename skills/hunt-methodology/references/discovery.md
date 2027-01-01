# Discovery

## Discovery — Recon: petakan luas sekali, lalu diff

Urutan pasif → aktif, selalu di dalam scope tertulis: seeds → subdomain
pasif lalu aktif/permutasi → resolve → probe HTTP/teknologi/port →
screenshot. Lalu crawl terautentikasi untuk semua peran, kumpulkan JS,
ekstrak endpoint/parameter, URL historis, dokumentasi API/Swagger/skema
GraphQL. Untuk Web3: petakan graf kontrak + peran + aliran dana, dan
**jalankan test suite target lebih dulu**— baseline hijau adalah titik
berdiri (XOXNO: 3.117 test) dan test yang ada memberi tahu invariant apa
yang dianggap penting oleh timnya. Prinsip Katie Paxton-Fear: **tekan
semua tombol secara manual sebelum men-fuzz apa pun.**

Disiplin scope-guard (dari lab101, diperkuat): scope program disalin
**kata per kata**ke dossier (in-scope, out-of-scope, aturan khusus,
batas rate, header identifikasi wajib) — bukan ringkasan dari ingatan;
tidak ada fase aktif terhadap target yang belum terdokumentasi di
dossier; dan scope **dicek ulang kesegarannya**bila kembali ke program
setelah berminggu-minggu (scope berubah; peringatan basi ±30 hari).
Terakhir di fase ini: **fingerprint terhadap watchlist CVE**— bila
tumpukan target cocok dengan produk yang CVE-nya paling sering dibayar
di Hacktivity (Confluence/Jira, Next.js, Langflow, Kibana, PAN-OS,
Grafana, GitLab; skor EPSS dari FIRST sebagai prioritas), uji CVE
spesifik itu secara eksplisit alih-alih hanya mengandalkan scanning
generik; instans tak ter-patch di dunia nyata adalah alasan kelas ini
tetap berbayar.

**Konstanta pacing jalur Web/aplikasi (default — berlaku bila program
tidak menetapkan yang lebih ketat; program yang lebih ketat selalu
menang):**probing aktif **≤1 request/detik per host**; **satu prober
aktif per host**pada satu waktu; respons **429 berarti host itu
dihentikan untuk segmen sesi itu dan dicatat sebagai sinyal target**
— bukan putusan blocked atas lead-nya; dan throttling oleh tooling
kita sendiri tidak pernah dilaporkan sebagai perilaku target.
Konstanta ini hanya untuk jalur Web/aplikasi; kerja Web3 berbasis
fork tidak memakainya. (Pola dari AgntX-Hunter/
BP5, pass 2 — pola saja.)

**Closeout fase — tutup sweep sebelum lanjut (mengikat):**recon/sweep
tidak selesai hanya karena waktu habis. Sebelum masuk Uji dalam, audit
handoff-nya: permukaan yang benar-benar terjangkau diukur terhadap
peta (endpoint/kontrak/fungsi yang belum teruji dicatat, bukan
dianggap bersih), setiap lead dan permukaan bernilai tinggi diberi
status eksplisit — teruji, lead terbuka, terblokir dengan sebab, atau
dieksklusi dengan dasar yang bisa dibuktikan (duplikat bentuk lain,
di luar scope menurut teks program, pihak ketiga, artefak parser) —
dan celah yang belum teruji diserahkan tertulis ke fase berikutnya.
Closeout **tidak men-triase dan tidak berburu**: ia tidak menilai
kelayakan temuan (itu Gerbang Validasi Validasi) dan tidak menguji
bentuk baru yang kebetulan terlihat; bentuk itu masuk catatan untuk
Uji dalam. Resource fase ini dilepas eksplisit: sesi/profil browser,
proses latar, dan state akun uji dikembalikan ke keadaan awal atau
dicatat sebagai masih terikat beserta pemiliknya. Handoff yang
menyisakan lead tanpa status adalah handoff gagal — lead yatim tidak
boleh hilang hanya karena fase berganti.

### Coverage ledger (Discovery/3)
Recon dan uji dalam dicatat sebagai ledger unit × batas × kelas kelemahan, tiap unit berstatus eksplisit: belum disentuh, teruji bersih, ada lead, terblokir, atau dieksklusi dengan dasar. Untuk live-test web, ledger WSTG (12 kategori) jadi peta cakupan agar kategori yang belum disentuh terlihat, bukan terlupakan. Ledger ini yang diaudit closeout Discovery dan diperbarui selama Uji dalam; klaim cakupan tanpa ledger tidak diterima. Pelajaran hunter X (riset 27 Des 2026, pola ditulis ulang): jangan lempar seluruh wildcard scope ke satu run agent — kelompokkan 3–5 host terkait per run dan ukur checks per host, bukan cuma findings (@mdp_sec); subdomain enumeration jangan percaya satu resolver, beri skor confidence per host dan uji tool di lab wildcard/palsu sebelum recon (@TheShahzada); baca file JavaScript termasuk lazy-loaded chunks sebelum klik manual, endpoint fitur tersembunyi tetap terlihat di JS (@zack0x01_); access control: uji identifier dari request vs session dan aksi sekunder export/download yang sering lupa cek otorisasi (@mihad0x1); temuan dirantai sampai dampak penuh, jangan berhenti di injection point (@__nav1n_); statistik laporan per kelas bug + status triage dicatat agar signature kelas terkuat terbaca (@Bicktivism); benchmark harness terhadap ground truth, coverage metrik utama, ledger per item wajib verdict (@auditorweb3). Jalur subdomain enumeration masing-masing tool dijalankan terpisah lalu digabung dan didedupe, karena beda tool beda hasil: subfinder (pasif cepat), amass (pasif+aktif dalam), subzada (49 sumber pasif + bukti DNS + prioritas target, terpasang ~/.local/bin/subzada dari github.com/theshahzada/subzada MIT; mode --passive untuk tanpa sentuh target, --probe/--active hanya scope yang mengizinkan). Keluaran satu tool boleh diverifikasi tool lain (subfinder | subzada check). Bahan belajar hunter lain dicatat: video AI bug hunting 5 fase @amahrous79, writeup business logic @mihad0x1, HuntDeck @mdp_sec. Setiap hunt memperbarui dua ruang pasangan pada giliran yang sama — Coverage Galian per Program (persentase galian, checklist tahap, vonis, permukaan belum disentuh) dan Portofolio Bug Bounty (status program) — hunt belum selesai dilaporkan sebelum keduanya sinkron.

### Checklist metode per program (mengikat, semua fase)
Setiap hunt wajib punya checklist metode berupa **subset relevan
terpilih skor permukaan, maks ±40 metode**, dipilih dari peta scope
Untuk membuat daftar dari file metode lokal, jalankan
`python3 scripts/hunt.py checklist <methods.txt> --maks 40
--kata oracle,vault` dari folder `hunt-methodology`; simpan hasilnya
di workspace hunt, bukan di paket skill. Skrip ini hanya memberi
peringkat kata kunci, bukan memilih atau memvalidasi kelas secara
otomatis. Sisanya
berstatus **tidak dipilih**dengan alasan satu baris — bukan vonis
bersih/tidak berdampak, dan tetap bisa dipakai bila permukaan
target cocok; metode lemah/tidak terpilih bukan jalur utama.
Targetnya 100% permukaan bernilai, bukan 100% metode. Tiap metode
terpilih berstatus eksplisit: **dicoba**(wajib bukti artefak:
log tool/fork, diff saldo, respons, atau angka terurai dari
berkas — boolean ketikan dan membaca kode saja bukan dicoba),
**belum dicoba**, atau **tidak relevan**(alasan tertulis yang
bisa diperiksa). Vonis nol hanya berlaku untuk metode yang
benar-benar dicoba; laporan hunt menyebut hitungan
dicoba/belum/tidak relevan/tidak dipilih apa adanya, ditampilkan
per program di ruang Coverage Galian per Program.
