# Metode Uji — infra-audit

## Format paket uji

Setiap paket uji dibatasi pada domain/repo/cluster/objek canary milik
sendiri. Hasil tool atau konfigurasi saja adalah lead; terbukti hanya bila
dampak terukur dan kontrol negatif bersih.

| Kolom | Arti |
|---|---|
| `invariant` | aturan edge, cache, DNS, CI/CD, atau resource yang wajib |
| `payload` | header, record, workflow, atau fixture canary minimal |
| `kontrol` | request/build/resource bersih pada jalur yang sama |
| `oracle` | state, cache, log, admission, atau artefak canary yang berubah |
| `batas` | host/repo/cluster sendiri, scope tertulis, dan permintaan minimal |

## Routing paket ke kelas

| ID | Kelas/invariant | Metode dan referensi | Paket |
|---|---|---|---|
| INFRA-PARSER-01 | 24 — lapisan parser/edge membuat keputusan konsisten | `edge-cache.md` | Smuggling, HTTP/3, QPACK, desync |
| INFRA-CACHE-01 | 25 — cache terikat pada pemohon/header/vhost yang berpengaruh | `edge-cache.md` | Poisoning, self-poison, cache key |
| INFRA-ASSET-01 | 26 — aset/secret tidak mengekspos data lintas runner atau tenant | `aset-dns.md` | Secret, config, bukti ekspor canary |
| INFRA-DNS-01 | 27 — DNS hanya menunjuk aset yang terklain dan dikendalikan | `aset-dns.md` | Dangling CNAME/A, wildcard, cookie parent |
| INFRA-CICD-01 | 28 — workflow/cache tidak menjalankan konteks atau rahasia yang tidak sah | `cicd-dos.md` | PR context, cache cross-ref, OIDC subject |
| INFRA-DOS-01 | 29 — satu input kecil tidak menghabiskan/menahan resource bersama | `cicd-dos.md` | Amplifikasi, parser, timeout, resource cap |

## Prompt eksekusi per kelas

Generator mengikat ID kelas ke payload, kontrol, oracle, dan tool
terbatas yang tepat. Jalankan dari folder skill ini:

```bash
python3 ../hunt-methodology/scripts/tool_prompt.py list --arena infra-audit
python3 ../hunt-methodology/scripts/tool_prompt.py prompt infra-audit INFRA-DNS-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

Prompt tidak mengeksekusi perintah. Tool aktif hanya dipakai setelah
scope, kepemilikan canary, batas request, dan aturan otomasi diverifikasi;
DoS dan parser desync hanya pada fixture lokal.

## Varian uji

- **Cache input tak terkunci & Host-ignoring key (kelas 25):**
  header/parameter pengubah respons di luar kunci cache; kunci
  hanya-path meracuni lintas-vhost (Pingora). Selalu cache-buster
  milik sendiri.
- **Cache internal framework (kelas 25):**parameter internal pengubah
  tipe respons tak terkunci di cache framework (Top-10 2025 #7),
  bukan hanya CDN.
- **Desync tunnel Upgrade + obfuskasi TE (kelas 24):**proxy
  passthrough mentah tanpa 101 backend melewati ACL/WAF; buktikan
  hanya pada antrean canary sendiri.
- **HTTP/2 CONNECT (kelas 24/17):**primitif SSRF/pindai internal yang
  dilewatkan cek SSRF HTTP/1 (Top-10 2025 #9).
- **Cache CI job-rendah → job-rilis (kelas 28):**cache bersama tak
  bertanda tangan dipulihkan job pemegang token publikasi; buktikan
  di replika sendiri.
- **Takeover × cookie parent (kelas 27/19):**subdomain menggantung
  menerima cookie sesi berdomain parent; bukti sesi sendiri, laporkan
  segera, lepaskan klaim.


## Catatan hunt infra

- Dua permukaan yang paling mudah terlupa (saran API): **worker/
  webhook sesudah respons HTTP**(otorisasi asinkron — dinilai di
  berkas 02 kelas 15) dan **updater/installer sesudah aplikasi
  terpasang**(dinilai di berkas 04).
- Aset nonproduksi (staging, dev, demo) sering in-scope sebagai domain
  tetapi datanya produksi — periksa kebijakan program soal lingkungan
  mana yang dihitung.


## Deception pasif & kelas tipis edge

Triase deception pasif sebelum probe aktif (banner umpan, layanan tak
masuk akal, objek tanpa fungsi bisnis; indikator lemah bukan vonis,
tersangka belum dipakai dari permukaan hunt), watermark canary
catatan verifikasi lewat ekspor/log, revalidasi cache privat sesudah
pencabutan (304 sesudah cabut = temuan), kesepakatan parser sebelum
efek samping, SPF/DKIM/DMARC domain sendiri, bucket/presigned +
artefak ekspor sesudah cabut, cache CI + catatan verifikasi artefak,
amplifikasi DoS terukur terbatas pada aset sendiri.


## Edge/cache/updater

Cache self-poison/revision affinity, subdomain trust-correlation,
0.CL/client desync koneksi sendiri, updater verify-race/verified
tuple, FFI parser fuzz/cursor concordance. Lab ,
, .


## Traffic, scope, dan audit log

Analisis traffic HAR/Burp yang sudah disunting untuk membuat inventaris
endpoint dan petunjuk parameter. Jangan menyimpan kredensial pada antrean
permintaan atau log; operator meninjau host dan mengirim permintaan secara
manual setelah scope dicek ulang. Deduplikasi workspace dan rencana
confirm/refute harus menyimpan artefak tanpa rahasia. Aksi cloud hanya
dijalankan setelah approval operator atas teks perintah yang persis.


## Konfigurasi agen dan supply-chain skill
Konfigurasi agen adalah permukaan eksekusi: hooks, MCP, izin, env,
dan berkas instruksi dipindai seperti kode; skill pihak ketiga
adalah artefak supply-chain yang ditinjau dan di-pin sebelum
dipasang, tidak pernah dari unggahan ulang tak resmi. Peta
trifecta mematikan per alur agen (data privat + konten tak
tepercaya + kanal keluar dalam satu runtime) dan putus satu
kakinya. Buat peta dari fixture lokal; jangan menghubungkan data
privat nyata ke kanal egress saat uji.


## CI cache lintas ref

- **restore-keys fallback:**ref asing panaskan cache prefix sama, build protected memakai fallback; terbukti bila artefak penanda asing dikonsumsi. Kontrol: exact key + hash lockfile.


## Metode tambahan

- **Admission webhook timeout fail-open:**Aset/input: cluster lokal, validating webhook canary sengaja lambat melewati timeout saat admission workload penanda. Kontrol negatif: webhook menjawab cepat menolak workload yang sama. Vonis: TERBUKTI bila workload terlarang tetap admitted saat timeout (failurePolicy longgar); tidak terbukti bila timeout menolak/menunda admission. Batas izin: cluster lokal/namespace canary sendiri.
- **HTTP/3 QPACK header differential:**Aset/input: proxy HTTP/3 + backend canary sendiri, header duplikat/kasus campuran yang ter-decode beda di proxy (ACL) vs backend (otorisasi). Kontrol negatif: header tunggal kanonis memberi keputusan sama di dua lapisan. Vonis: TERBUKTI bila proxy mengizinkan berdasar nilai satu dan backend bertindak berdasar nilai lain pada resource canary; tidak terbukti bila salah satu lapisan menolak duplikat. Batas izin: proxy/backend canary sendiri atau scope tertulis, tanpa desync antrean pihak lain.


## Metode tool — amass

- **ASN/blok IP → host di luar daftar subdomain:**reverse mapping organisasi
  menemukan host in-scope yang tak ada di daftar awal, kepemilikan terverifikasi.
  Kontrol: IP tetangga bukan milik target tidak diklaim.
- **Sertifikat SAN liar:**nama di SAN yang tak ter-resolve ditelusuri;
  vonis bila nama SAN hidup dan milik target. Kontrol: nama acak tidak ada.
- **Diff permukaan antarwaktu:**enumerasi berkala, host baru/menghilang;
  vonis bila host baru terverifikasi scope. Kontrol: snapshot sama diulang tetap.
Hasil mentah = lead; vonis dari verifikasi kepemilikan/scope, bukan output tool.


## Metode tool — subfinder, naabu, dnsx

- **subfinder **subdomain menggantung, rekursi label,
  wildcard gate. Kontrol: label acak tidak resolve, wildcard terdeteksi.
- **naabu **port non-HTTP terbuka, rantai CDN-aware,
  rate policy. Kontrol: port tertutup diam, host canary dikenal.
- **dnsx **resolusi massal, dangling record, wildcard.
  Kontrol: nama mustahil NXDOMAIN, wildcard sama untuk label acak.
- Tidak ada runner tool dalam paket ini. Jalankan tool secara manual
  hanya setelah scope dan aturan otomasi program diperiksa; output
  mentah tetap lead, bukan temuan.


## Templat uji siap pakai

Bukti dibuat di repo/domain canary sendiri. Penanda unik tiap
putaran, misalnya `CANARY-7f3a`. Konfigurasi yang terbaca saja
adalah lead; terbukti perlu dampak terukur di canary + kontrol.

**INFRA-CICD-01 — konteks workflow tidak menjadi perintah shell.**
Judul/isi dari luar tidak boleh jadi
perintah. Di repo canary sendiri, buat workflow yang meniru pola
target, lalu buka PR berjudul penanda:

```text
Judul PR canary: $(echo CANARY-7f3a)
```

Pola aman yang dibandingkan:

```yaml
env:
  JUDUL: ${{ github.event.pull_request.title }}
run: echo "$JUDUL"
```

Sinyal: penanda tercetak sebagai hasil perintah, bukan sebagai
teks judul. Kontrol: judul teks biasa tercetak apa adanya.
Jangan pernah membuka PR uji seperti ini ke repo orang lain.

**INFRA-CICD-01 — `pull_request_target` tidak menggabungkan checkout PR dengan rahasia.**
Periksa pasangan berbahaya ini di berkas
workflow target (baca saja):

```bash
grep -n "pull_request_target" -A5 .github/workflows/*.yml
grep -n "actions/checkout" -A3 .github/workflows/*.yml
```

Sinyal lead: trigger itu + checkout kode kepala PR + rahasia
tersedia. Buktinya tetap di repo canary yang meniru polanya.

**INFRA-DNS-01 — DNS canary tidak menunjuk layanan yang belum dikendalikan.**
Nama canary yang menunjuk layanan yang sudah
tidak diklaim:

```bash
dig +short <subdomain-canary> CNAME
dig +short <subdomain-canary> A
```

Kontrol: nama acak yang tidak ada (NXDOMAIN). Sinyal: CNAME
menunjuk layanan pihak ketiga yang bisa diklaim ulang. Jangan
mengklaim aset program; catat dan laporkan, klaim hanya atas
domain canary sendiri untuk membuktikan mekanismenya.

**INFRA-CACHE-01 — header penanda tidak tersimpan lintas pemohon.**
Header penanda tidak boleh tersimpan untuk pengunjung lain:

```bash
curl -s -H "X-Canary: CANARY-7f3a" "https://<host>/halaman?cb=CANARY-7f3a"
curl -s "https://<host>/halaman?cb=CANARY-7f3a"
```

Sinyal: respons kedua membawa penanda padahal tidak mengirimnya.
Kontrol: parameter `cb` unik lain bersih. Hanya halaman canary/
publik yang memang in-scope, jumlah permintaan kecil.

**INFRA-CICD-01 — klaim OIDC terikat repo/ref dan audience yang benar.**
Klaim subjek token CI harus terikat repo+ref yang benar.
Di repo canary, minta token OIDC bertujuan canary lalu tampilkan
hanya klaim yang relevan dengan nama, tanpa mencetak token atau secret:

```yaml
permissions:
  id-token: write
steps:
  - run: echo "subjek harus repo+ref canary ini saja"
```

**INFRA-PARSER-01 — lapisan edge dan backend membentuk keputusan yang sama.**
Gunakan proxy/backend canary lokal dan satu permintaan per varian:

```text
Header tunggal:
X-Canary: CANARY-7f3a

Header duplikat:
X-Canary: CANARY-7f3a
X-Canary: CANARY-SALAH

Kata kunci:
Transfer-Encoding: chunked
Transfer-Encoding:
```

Kontrol: header tunggal kanonis menghasilkan keputusan sama pada
edge dan backend. Sinyal: edge mengizinkan nilainya sedangkan backend
mengambil nilai lain yang mengubah state canary. Berhenti sesudah satu
pasangan; jangan desync antrean pihak lain.

**INFRA-ASSET-01 — konfigurasi dan artefak canary tidak membocorkan lintas tenant.**
Di repo/host/secret fixture milik sendiri, sisipkan penanda inert:

```text
CANARY_SECRET_7f3a=CANARY-7f3a
CANARY_EXPORT=owner-canary/ref-canary
```

Kontrol: build/tenant canary kedua tidak menerima penanda. Sinyal:
secret, log, atau artefak canary muncul pada tenant/runner lain.
Jangan menambah, membaca, atau mengekspor secret target nyata.

**INFRA-DOS-01 — satu input canary tidak menghabiskan resource bersama.**
Gunakan fixture lokal dengan timeout dan ukuran yang sudah dibatasi:

```text
input-regex: "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa!" untuk pola "(a+)+$"
payload-size: 64 bytes
complexity: satu array/one-off loop
timeout: 2 detik
```

Kontrol: teks normal dengan ukuran sama selesai di bawah timeout.
Sinyal: proses canary menembus timeout atau lonjakan CPU/memori
terukur. Jangan banjir endpoint atau ulangi ketika dampak non-canary.

Sinyal: peran cloud menerima subjek dari repo/ref lain. Buktikan
dengan repo canary kedua milik sendiri, bukan repo program.

Dependensi — nama paket internal yang belum terdaftar di registry
publik adalah lead; jangan mendaftarkan nama milik program.
Buktikan mekanismenya dengan nama canary karangan sendiri.

Catatan tiap uji: aset in-scope, perintah persis, hasil uji,
hasil kontrol, vonis satu baris.
