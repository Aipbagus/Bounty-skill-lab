# bounty-skill-lab

Paket skill bug bounty kami, satu arsitektur rapi: **satu skill = satu folder**,
detailnya tinggal di `references/` skill pemiliknya, dan kode yang
dijalankan tinggal di `scripts/` skill pemiliknya. Tidak ada berkas detail
berserakan di akar, tidak ada folder per proyek eksternal.

**Pengujian berizin saja.** Hanya target dalam scope program resmi, sistem
sendiri, atau lab lokal. Aturan main lengkap di [RULES.md](RULES.md).

## Isi

| Skill | Pakai saat |
|---|---|
| `hunt-methodology` | Awal sesi / tersesat di target — alur gabungan 10 tahap |
| `web3-audit` | Target smart contract / program on-chain |
| `web-api-audit` | Target web / API |
| `app-audit` | Target aplikasi mobile / desktop / Electron |
| `ai-audit` | Target fitur AI / LLM / agen |
| `infra-audit` | Target infrastruktur / CI-CD / edge |
| `report-writing` | Sebelum menulis laporan — gerbang format per venue |
| `program-radar` | Memilih / memantau program, delta segar |

Plus `RULES.md` — aturan main: scope dulu, triase keterjangkauan 5 request,
canary sendiri, kontrol negatif, PoC dua kali + matriks identitas, hygiene
operasional, timebox, 8 pertanyaan gerbang, pencabutan kredensial akhir
ronde, gerbang tracker/deprecation/rilis, submit keputusan operator.

## Alur gabungan (mengikat)

**Triase → scope → recon → mapping → discovery → canary → uji dalam
(+ prove/escalate/chaining) → artefak → validasi → laporan.**

Depan mengejar sinyal (triase 5 request, recon/mapping/discovery dengan
routing input→kelas, rute lebar vs dalam, timebox); belakang tidak
dilonggarkan (canary sendiri, artefak ber-hash, PoC dua kali, kontrol
negatif, Gate 8/9/10, kelas fund-loss, 8 pertanyaan gerbang). Detail
per tahap, routing, chaining, dan aturan balik tahap:
`skills/hunt-methodology/references/alur-gabungan.md`.

Metode adalah acuan, bukan batas: sesudah subset dicoba tetap gali sampai
celah terkecil. Metode terblokir dilewati beralasan, bukan titik berhenti.
Vonis nol hanya untuk metode yang benar-benar dicoba dengan artefak.
Tutup ronde: cabut kredensial/objek uji, catat buku hasil.

## Install

```bash
bash install.sh --hermes    # salin skills/*/ ke ~/.hermes/skills/
bash install.sh --claude    # salin skills/*/ ke ~/.claude/skills/
bash install.sh --muse      # salin skills/*/ ke ~/workspace/custom-skills/
bash install.sh --hermes --claude --muse
```

Sesudah install, mulai sesi baru / muat ulang skill. Tiap folder skill
mandiri — hapus foldernya untuk mencopot.

## Tata letak repo

```
skills/<nama>/SKILL.md          # alur ringkas + routing + kode yang dijalankan
skills/<nama>/scripts/*.py      # kode lokal skill itu (analisis/artefak/cek)
skills/<nama>/references/*.md   # detail pendukung skill itu saja
RULES.md                        # aturan main
LICENSE                         # lisensi repo ini
install.sh                      # installer (--hermes | --claude | --muse)
README.md                       # berkas ini
```

Aturan penempatan: berkas baru masuk folder skill pemiliknya; topik baru yang
benar-benar mandiri jadi folder skill baru; tidak ada berkas `*-detail-*` di
akar dan tidak ada folder per sumber eksternal — pola dari sumber lain
ditulis ulang sebagai metode kami dengan atribusi di skill pemiliknya.

## Kode tiap skill (cek sendiri)

```bash
for s in skills/*/scripts/*.py; do python3 "$s" --self-test 2>/dev/null || python3 "$s" self-test; done
```

Tiap `SKILL.md` membuka dengan cek bunuh cepat → alur bernomor → tabel
routing sinyal→langkah → blok kode → kriteria vonis. Detail panjang tidak
di SKILL.md; ia di `references/` (termasuk `lengkap.md`).

## Status

Repo privat uji coba arsitektur. Isi disalin dari paket hunt kami yang
berjalan (metodologi alur gabungan + arena web3/web-api/aplikasi/AI/infra +
laporan + radar) dan ditata ulang ke struktur di atas; belum menggantikan
repo skill/lab lama sampai terbukti enak dipakai.
