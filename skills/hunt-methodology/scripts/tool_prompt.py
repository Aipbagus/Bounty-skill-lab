#!/usr/bin/env python3
"""Generate scope-gated, class-specific prompts for approved security tests."""

import argparse
import pathlib
import re
import sys
import tempfile

SKILLS_DIR = pathlib.Path(__file__).resolve().parents[2]
IS_REPOSITORY_LAYOUT = (SKILLS_DIR.parent / "RULES.md").is_file()
ARENAS = (
    "web-api-audit",
    "web3-audit",
    "app-audit",
    "ai-audit",
    "infra-audit",
)
TOOLS = {
    "web-api-audit": (
        "curl/httpie for one manually reviewed request; browser devtools for "
        "client behavior; local ZAP only when program automation rules permit."
    ),
    "web3-audit": (
        "Foundry forge/anvil/cast, snforge, or a local test runner against a "
        "local fork/testnet fixture; never mainnet."
    ),
    "app-audit": (
        "adb on your own emulator/device, plus jadx/apktool for local static "
        "inspection; Frida only on your own app/device when authorized."
    ),
    "ai-audit": (
        "The approved AI feature with canary-only data, its local evaluation "
        "harness, or a local MCP fixture; no real secret or unapproved egress."
    ),
    "infra-audit": (
        "Local repository/configuration tools, dig for owned canary DNS, and "
        "curl for an explicitly in-scope canary endpoint; no broad scanning."
    ),
}
CLASS_ID = re.compile(r"^[A-Z][A-Z0-9-]+$")
REFERENCE_FILE = re.compile(r"([A-Za-z0-9_.-]+\.md)")


def parse_cases(arena):
    """Read class routing from the arena's authoritative method table."""
    methods = SKILLS_DIR / arena / "references" / "metode-uji.md"
    cases = {}
    for line in methods.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if (
            len(cells) < 4
            or cells[0] == "ID"
            or not CLASS_ID.fullmatch(cells[0])
        ):
            continue
        class_id, invariant, references, package = cells[:4]
        names = REFERENCE_FILE.findall(references)
        refs = ["references/metode-uji.md"]
        for name in names:
            path = f"references/{name}"
            if path not in refs and (methods.parent / name).is_file():
                refs.append(path)
        if class_id in cases:
            existing = cases[class_id]
            if invariant not in existing["invariants"]:
                existing["invariants"].append(invariant)
            if package and package not in existing["packages"]:
                existing["packages"].append(package)
            for ref in refs:
                if ref not in existing["references"]:
                    existing["references"].append(ref)
            continue
        cases[class_id] = {
            "id": class_id,
            "invariants": [invariant],
            "packages": [package] if package else [],
            "references": refs,
        }
    return cases


def list_cases(arena):
    cases = {}
    for name in ARENAS if arena == "all" else (arena,):
        for class_id, case in parse_cases(name).items():
            cases[(name, class_id)] = case
    return cases


def read_record(path, label):
    record = pathlib.Path(path)
    if record.is_symlink() or not record.is_file():
        raise ValueError(f"{label} harus berupa file biasa, bukan symlink: {record}")
    contents = record.read_text(encoding="utf-8")
    if not contents.strip() or re.search(
        r"(?im)^\s*-\s*$|TODO|TBD|\[ISI\]|<program>", contents
    ):
        raise ValueError(f"{label} masih kosong atau berisi placeholder: {record}")
    return record


def build_prompt(arena, case, scope_record, canary_record):
    invariant = "\n".join(f"- {value}" for value in case["invariants"])
    package = "\n".join(
        f"- {value}" for value in case["packages"]
    ) or "- Pilih satu paket dari referensi."
    if IS_REPOSITORY_LAYOUT:
        prefix = f"skills/{arena}"
    else:
        prefix = f"../{arena}"
    references = "\n".join(
        f"- `{prefix}/{ref}`" for ref in case["references"]
    )
    return f"""# Prompt uji berizin — {case['id']}

Lakukan satu putaran pengujian terbatas untuk kelas berikut. Jangan
menganggap prompt ini sebagai bukti otorisasi atau izin tambahan.

## Prasyarat wajib

1. Baca `RULES.md` dari checkout bila tersedia, serta
   `hunt-methodology/SKILL.md` dan semua referensi kelas di bawah.
   Jika `RULES.md` tidak ada pada instalasi skill, batas keselamatan di
   prompt ini tetap berlaku.
2. Baca catatan scope `{scope_record}` dan canary `{canary_record}`.
   Pastikan aset, versi, jenis uji, dampak yang diizinkan, serta batas
   request/aksi tertulis eksplisit. Jangan menyalin rahasia atau data pribadi.
3. Jika salah satu catatan tidak membuktikan izin dan kepemilikan canary,
   atau ada isian/izin yang ambigu, **jangan jalankan tool**. Laporkan apa
   yang perlu dikonfirmasi operator.
4. Pilih hanya tool yang tersedia dan diizinkan oleh program: {TOOLS[arena]}
   Jangan memasang tool, mengirim data ke layanan eksternal, atau mengganti
   target ketika tool yang diperlukan tidak tersedia.

## Kelas dan paket

ID: `{case['id']}`
Invarian:
{invariant}

Paket terpetakan:
{package}

Referensi otoritatif:
{references}

Gunakan payload, kontrol negatif, oracle, dan batas yang tertulis pada
referensi kelas. Ganti semua placeholder hanya dengan nilai canary yang
tercantum di catatan. Jika payload contoh tidak aman untuk lingkungan yang
diizinkan, jangan jalankan; usulkan varian fixture lokal terlebih dahulu.

## Prosedur eksekusi

1. Catat baseline dari objek/akun/fixture canary sendiri.
2. Jalankan **satu** payload dan kontrol pasangannya, ubah satu variabel
   saja, dalam batas yang tercatat. Untuk race, parser desync, SSRF, atau
   resource-exhaustion, gunakan fixture lokal/canary khusus dan batas
   eksplisit; jangan uji terhadap antrean, layanan internal, atau pengguna
   pihak lain.
3. Tangkap hasil tool, waktu, versi/build, dan state sebelum/sesudah.
   Redaksi token, cookie, secret, data pribadi, serta informasi target yang
   tidak boleh disebarkan.
4. Bandingkan hasil dengan oracle kelas. Refleksi teks, status berubah,
   output scanner, konfigurasi, atau jailbreak saja adalah **lead**, bukan
   bukti dampak.
5. Hentikan segera bila dampak canary terbukti, batas terlampaui, tool
   menyentuh data bukan milik kita, atau muncul efek tak terduga. Jangan
   melakukan eksploitasi lanjutan atau mengulang efek samping.

## Hasil yang diminta

Laporkan: `ID`, tool/perintah persis (tanpa rahasia), payload dan kontrol
yang dipakai, baseline, hasil/oracle, artefak lokal yang dibuat, batas
scope yang diverifikasi, serta verdict `TERBUKTI`, `LEAD`, `TIDAK TERBUKTI`,
atau `TERBLOKIR` dengan alasannya. Jangan menyatakan kelas bersih bila
tidak diuji. Jangan submit laporan atau mengubah state program tanpa
perintah operator yang eksplisit.
"""


def self_test():
    all_cases = list_cases("all")
    expected = {
        ("web-api-audit", "WA-AUTH-01"),
        ("web-api-audit", "WA-CRYPTO-01"),
        ("web-api-audit", "WA-PROTO-01"),
        ("web3-audit", "W3-ACC-01"),
        ("app-audit", "APP-IPC-01"),
        ("ai-audit", "AI-RAG-01"),
        ("infra-audit", "INFRA-DNS-01"),
    }
    assert expected <= all_cases.keys()
    assert len(all_cases) == 50, len(all_cases)
    assert ("web-api-audit", "ID") not in all_cases
    covered_classes = set()
    for case in all_cases.values():
        for invariant in case["invariants"]:
            match = re.match(r"\s*(\d+)(?:-(\d+))?\s*[—-]", invariant)
            if match:
                start = int(match.group(1))
                end = int(match.group(2) or start)
                covered_classes.update(range(start, end + 1))
    assert covered_classes == set(range(1, 41)), sorted(
        set(range(1, 41)) - covered_classes
    )
    with tempfile.TemporaryDirectory() as temp_dir:
        temp = pathlib.Path(temp_dir)
        scope = temp / "scope.md"
        canary = temp / "canary.md"
        scope.write_text("In-scope local test fixture.", encoding="utf-8")
        canary.write_text("Canary account and object are mine.", encoding="utf-8")
        assert read_record(scope, "scope") == scope
        assert read_record(canary, "canary") == canary
        for (arena, class_id), case in all_cases.items():
            assert case["invariants"], class_id
            assert case["packages"], class_id
            assert case["references"], class_id
            prompt = build_prompt(arena, case, scope, canary)
            assert f"ID: `{class_id}`" in prompt
            assert TOOLS[arena] in prompt
        blank_scope = temp / "blank-scope.md"
        blank_scope.write_text("# Scope\n\n- \n", encoding="utf-8")
        try:
            read_record(blank_scope, "scope")
        except ValueError:
            pass
        else:
            raise AssertionError("scope template yang belum diisi harus ditolak")
        case = all_cases[("web-api-audit", "WA-AUTH-01")]
        prompt = build_prompt(
            "web-api-audit", case, scope, canary
        )
        assert "WA-AUTH-01" in prompt
        assert "jangan jalankan tool" in prompt
        assert "kontrol pasangannya" in prompt
        assert "curl/httpie" in prompt
    print(f"SELF-TEST OK tool_prompt.py ({len(all_cases)} class routes)")


def main():
    parser = argparse.ArgumentParser(
        description="Buat prompt eksekusi berizin per kelas/invarian."
    )
    parser.add_argument("--self-test", action="store_true")
    subparsers = parser.add_subparsers(dest="command")
    list_parser = subparsers.add_parser("list", help="Daftar ID kelas")
    list_parser.add_argument("--arena", choices=("all",) + ARENAS, default="all")
    prompt_parser = subparsers.add_parser(
        "prompt", help="Buat prompt untuk satu ID kelas"
    )
    prompt_parser.add_argument("arena", choices=ARENAS)
    prompt_parser.add_argument("class_id")
    prompt_parser.add_argument("--scope-record", required=True)
    prompt_parser.add_argument("--canary-record", required=True)
    args = parser.parse_args()

    if args.self_test:
        self_test()
        return
    if args.command == "list":
        for (arena, class_id), case in sorted(list_cases(args.arena).items()):
            print(f"{arena}\t{class_id}\t{' / '.join(case['invariants'])}")
        return
    if args.command == "prompt":
        if not CLASS_ID.fullmatch(args.class_id):
            parser.error("class_id harus berupa ID kelas yang valid")
        case = parse_cases(args.arena).get(args.class_id)
        if case is None:
            parser.error(
                f"ID {args.class_id!r} tidak ditemukan di arena {args.arena}"
            )
        try:
            scope = read_record(args.scope_record, "Catatan scope")
            canary = read_record(args.canary_record, "Catatan canary")
        except ValueError as error:
            parser.error(str(error))
        print(build_prompt(args.arena, case, scope, canary))
        return
    parser.print_help()
    sys.exit(2)


if __name__ == "__main__":
    main()
