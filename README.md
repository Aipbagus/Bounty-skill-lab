# bounty-skill-lab

Ini skill bug bounty kami. Susunannya sederhana: **satu skill, satu folder**.
Penjelasan panjang tinggal di `references/` folder itu, kode yang
dijalankan tinggal di `scripts/` folder itu. Tidak ada file detail
berserakan di luar.

Hanya uji target yang masuk scope program resmi, sistem sendiri, atau
lab lokal. Aturan mainnya di [RULES.md](RULES.md).

## Isi

| Skill | Pakai saat |
|---|---|
| `hunt-methodology` | Awal sesi / tersesat di target — alur kita 10 tahap |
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

## Alur kita

**Triase → scope → recon → mapping → discovery → canary → uji dalam
(+ prove/escalate/chaining) → artefak → validasi → laporan.**

Bagian depan untuk cepat menemukan sinyal: triase 5 request, recon,
mapping, discovery. Bagian belakang tidak boleh longgar: canary sendiri,
artefak ber-hash, PoC dua kali, kontrol negatif, Gate 8/9/10, kelas
fund-loss, 8 pertanyaan gerbang. Detail tiap tahap ada di:
`skills/hunt-methodology/references/alur-kita.md`.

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

Tiap `SKILL.md` urutannya sama: kapan harus berhenti → alur bernomor →
kalau ketemu ini kerjakan itu → perintah kode → kriteria vonis.
Penjelasan panjang tidak di SKILL.md, tapi di `references/`.

## Status

Repo privat kami. Isinya metodologi kami sendiri plus arena
web3/web-api/aplikasi/AI/infra, laporan, dan radar, ditata dengan
susunan di atas. Belum menggantikan repo skill/lab lama sampai terbukti
enak dipakai di hunt sungguhan.
