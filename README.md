# Bounty Skill Lab

[![License: Proprietary](https://img.shields.io/badge/license-proprietary-red.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.x-3776AB.svg?logo=python&logoColor=white)](#prasyarat)
[![Platform](https://img.shields.io/badge/platform-Hermes%20%7C%20Claude%20%7C%20Muse-blue.svg)](#instalasi)

**Bounty Skill Lab** adalah koleksi skill yang terstruktur untuk membantu proses bug bounty dan penilaian keamanan secara berizin. Repository ini menggabungkan metodologi hunt, routing kelas kerentanan, inventarisasi permukaan, validasi bukti, dan persiapan laporan dalam format yang mudah dipasang ke agent environment.

Repository ini dirancang dengan prinsip **scope-first**: otorisasi dan batas target dipastikan sebelum pengujian, serta pembuktian dilakukan dengan canary milik sendiri, kontrol negatif, artefak ter-hash, dan timebox yang jelas.

> Gunakan repository ini hanya untuk target yang tercakup secara resmi, sistem milik sendiri, atau lab lokal. Aturan wajib tersedia di [RULES.md](RULES.md).

## Fitur Utama

- **Alur hunt terstruktur** dari triase hingga pelaporan.
- **Routing kelas kerentanan** untuk web/API, smart contract, aplikasi, AI/LLM, dan infrastruktur.
- **Payload dan invarian siap pakai** pada referensi metode setiap skill.
- **Gerbang validasi** untuk scope, prior art, versi, rilis, kontrol negatif, dan kualitas bukti.
- **Script inventarisasi dan pemeriksaan lokal** untuk menghasilkan artefak yang dapat direproduksi.
- **Prompt eksekusi per kelas/invarian** yang menghubungkan paket uji ke tool arena, kontrol, oracle, scope, dan canary.
- **Installer lintas agent** untuk Hermes, Claude Code, dan Muse.
- **Sinkronisasi instalasi yang aman** dengan manifest hash untuk mempertahankan perubahan lokal dan file milik pengguna.

## Skill yang Tersedia

| Skill | Fokus penggunaan |
|---|---|
| [`hunt-methodology`](skills/hunt-methodology/) | Triase, scope, recon, discovery, validasi, dan alur hunt secara end-to-end |
| [`web-api-audit`](skills/web-api-audit/) | Web, REST, GraphQL, authentication, authorization, browser, dan API edge |
| [`web3-audit`](skills/web3-audit/) | Smart contract, oracle, bridge, token, signature, akses, dan liveness |
| [`app-audit`](skills/app-audit/) | Android, iOS, desktop, Electron, IPC, storage, updater, dan deep link |
| [`ai-audit`](skills/ai-audit/) | Prompt injection, RAG, agent, tool calling, output, dan evaluasi model |
| [`infra-audit`](skills/infra-audit/) | DNS, CDN, CI/CD, cloud assets, edge, dan exposure infrastruktur |
| [`report-writing`](skills/report-writing/) | Struktur laporan, bukti, reproducibility, fund-loss, dan format venue |
| [`program-radar`](skills/program-radar/) | Pemantauan program, delta program, dan pencarian sumber resmi |

## Alur Kerja

Setiap ronde mengikuti urutan berikut:

```text
Triase → Scope → Recon → Mapping → Discovery → Canary
→ Uji Dalam → Artefak → Validasi → Laporan
```

Aturan operasional inti mencakup:

1. Verifikasi scope dan batas uji sebelum mengumpulkan sinyal.
2. Gunakan aset canary milik sendiri, fork, atau testnet lokal.
3. Jalankan control negative sebelum menarik kesimpulan.
4. Hindari aksi destruktif, mutasi pihak lain, atau ekstraksi dana.
5. Simpan bukti yang ter-hash dan reproducible.
6. Jalankan PoC yang aman dua kali sebelum menulis laporan.
7. Cabut kredensial dan objek uji pada akhir ronde.

Detail lengkap tersedia di [RULES.md](RULES.md).

## Prasyarat

- Python 3
- Bash
- Git
- Salah satu target agent yang didukung:
  - Hermes
  - Claude Code
  - Muse

Tidak ada dependency Python pihak ketiga yang wajib dipasang untuk script bawaan. Jalankan kode di environment yang terisolasi dan hanya terhadap target yang berizin.

## Instalasi

Pasang satu atau beberapa target menggunakan installer:

```bash
bash install.sh --hermes
bash install.sh --claude
bash install.sh --muse
```

Untuk memasang ke seluruh target sekaligus:

```bash
bash install.sh --hermes --claude --muse
```

Lokasi instalasi default:

| Target | Lokasi |
|---|---|
| Hermes | `~/.hermes/skills/` |
| Claude Code | `~/.claude/skills/` |
| Muse | `~/workspace/custom-skills/` |

Setelah instalasi, mulai session baru atau muat ulang konfigurasi agent agar skill terbaca.

## Prompt Eksekusi per Kelas

Daftar ID kelas/invarian dan buat prompt operasional yang mengambil
payload, kontrol, oracle, serta referensi dari arena terkait:

```bash
python3 skills/hunt-methodology/scripts/tool_prompt.py list --arena all

python3 skills/hunt-methodology/scripts/hunt.py init hunt/<program> --program <program>
# Isi scope.md dan canary.md; hapus placeholder sebelum membuat prompt
python3 skills/hunt-methodology/scripts/tool_prompt.py prompt web-api-audit WA-SSRF-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

Prompt generator hanya mencetak instruksi—tidak menjalankan request atau
payload. Catatan scope dan canary wajib tersedia; tool aktif tetap harus
diizinkan program dan diarahkan hanya ke aset canary. Bila scope, izin,
atau tool tidak jelas/tersedia, pengujian harus dihentikan dan dicatat
sebagai terblokir.

### Sinkronisasi dan pencopotan

Installer menyimpan manifest hash pada setiap folder skill. Sinkronisasi berikutnya akan:

- memperbarui file managed yang belum diubah pengguna;
- mempertahankan file yang telah dimodifikasi secara lokal;
- menghapus file managed lama hanya jika isinya masih sama dengan versi terinstal sebelumnya;
- menolak symlink pada jalur pemindahan yang dikelola.

Untuk mencopot sebuah skill, hapus folder skill terkait dari direktori target.

## Struktur Repository

```text
.
├── RULES.md
├── README.md
├── LICENSE
├── install.sh
└── skills/
    └── <nama-skill>/
        ├── SKILL.md
        ├── scripts/
        └── references/
```

- `SKILL.md`: routing singkat, instruksi eksekusi, dan kriteria keputusan.
- `scripts/`: utility Python untuk inventarisasi, evaluasi, validasi, atau pembuatan artefak.
- `references/`: metode, invarian, payload, kelas, oracle, dan kontrol negatif per skill.

## Menjalankan Pemeriksaan Bawaan

Setiap script dapat menjalankan self-test tanpa target eksternal:

```bash
for script in skills/*/scripts/*.py; do
  python3 "$script" --self-test 2>/dev/null || python3 "$script" self-test
done
```

Kompilasi semua script:

```bash
python3 -m compileall -q skills
```

Keluaran script bersifat informatif atau sebagai artefak awal; lead dan indikator risiko harus tetap dibuktikan dengan bukti, kontrol negatif, dan scope yang valid.

## Kontribusi

Saat menambah atau memperbarui skill:

- pertahankan satu folder per skill;
- letakkan dokumentasi rinci di `references/`;
- letakkan kode pelaksana di `scripts/`;
- gunakan payload yang hanya berlaku pada target berizin;
- sertakan kontrol negatif dan kriteria validasi;
- jalankan semua self-test sebelum commit;
- hindari menambahkan kredensial, data pribadi, atau bukti production ke repository.

## Keamanan dan Kepatuhan

Repository ini tidak ditujukan untuk pengujian target tanpa izin. Semua pengujian harus mengikuti scope program, aturan venue, hukum setempat, dan batasan yang tercantum di [RULES.md](RULES.md).

Tidak ada dokumentasi di repository ini yang menggantikan keputusan operator, verifikasi manual, atau persetujuan dari pemilik target.

## Lisensi

Repository ini menggunakan lisensi proprietary. Lihat [LICENSE](LICENSE) untuk ketentuan penggunaan dan distribusi.
