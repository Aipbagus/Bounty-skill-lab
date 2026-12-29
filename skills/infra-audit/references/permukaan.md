# Arena Edge, Domain & Infra

Permukaan di luar aplikasi itu sendiri: proxy dan cache di depannya,
domain dan DNS-nya, penyimpanan cloud-nya, dan pipa build yang
mengirimnya. Model kepercayaan dan bukti yang dibutuhkan berbeda dari
API biasa — karena itu bagian ini berdiri sendiri (saran taksonomi API
berbayar, 4 Des 2026). Setiap kelas memuat alur uji, tool (toolchain
terpasang kami), dan contoh nyata bila tersedia dari korpus
bugbounty.wiki (dibaca 4 Des 2026; angka wiki di bawah per tanggal
itu). Penggalian per kelas — cara kerja seharusnya, pola berhasil,
jalur uji per tahap, pola pertahanan sudut auditor — ada di berkas
detail yang dirujuk tiap kelas dan didaftar di akhir dokumen; buka
berkasnya saat menguji atau menulis rekomendasi kelas tersebut.

**Tool dasar infra:**subfinder + Amass (enumerasi subdomain), dnsx
(resolusi & record DNS), naabu (port), httpx (probing HTTP), Nmap
(identifikasi layanan), katana + gau (URL aktif & historis), nuclei +
template (lead miskonfigurasi/CVE), ffuf (konten tersembunyi).


## Permukaan

1. **Edge, proxy & cache**— CDN, reverse proxy, load balancer, cache
   bersama.
2. **Domain, DNS, cloud & aset eksternal**— DNS, subdomain, bucket
   penyimpanan, lingkungan nonproduksi, layanan pihak ketiga.
3. **CI/CD & rantai pasok**— workflow build, runner, dependensi,
   artefak rilis, signing.
