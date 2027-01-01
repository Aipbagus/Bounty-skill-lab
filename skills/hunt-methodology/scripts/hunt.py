#!/usr/bin/env python3
"""Alat alur hunt: init workspace, subset checklist, hash artefak. Lokal saja."""

import argparse, hashlib, pathlib, tempfile


def init(args):
    d = pathlib.Path(args.dir)
    (d / "evidence").mkdir(parents=True, exist_ok=True)
    files = {
        "triage.md": f"# Triase (tahap 0) — {args.program}\n\n- Listing aktif / impacts:\n- Ekonomi fee vs reward realistis:\n- Known-issues / tracker dibaca:\n- Keterjangkauan (maks 5 request):\n- Kelas fokus (1-2) + rute lebar/dalam:\n- Layak / tidak + alasan:\n",
        "scope.md": f"""# Scope (tahap 1) — {args.program}

## In-scope
-

## Out-of-scope
-

## Impacts in scope
-

## Test types, request limits, and automation rules
-

## Exclusion / fee / KYC / aturan laporan AI
-
""",
        "canary.md": f"""# Canary (tahap 5) — {args.program}

## Asset/build/fixture milik sendiri
-

## Account/object/data canary
-

## Test types and maximum actions explicitly allowed
-

## Control negative and expected oracle
-

## Prohibited actions and stop conditions
-

## Cleanup / revocation plan
-
""",
        "surface.md": "# Recon + Mapping (tahap 2-3)\n\n| Unit | Jenis input | Batas kepercayaan | Bisa diuji? | Catatan |\n|---|---|---|---|---|\n\nCakupan: unit teruji/total = % ; metode dicoba/subset = %\n",
        "discovery.md": "# Discovery (tahap 4)\n\n| Lead | Routing kelas | Skor | Canary yang dibutuhkan |\n|---|---|---|---|\n",
        "checklist.md": "# Checklist metode (subset maks 40, tahap 4-6)\n\n| Metode | Status | Bukti artefak / alasan |\n|---|---|---|\n",
        "validation.md": "# Validasi (tahap 8)\n\n- PoC dua kali hasil sama:\n- Kontrol negatif:\n- Matriks identitas:\n- Gate 8 tracker / 8X prior-art / 9 deprecation / 10 rilis shipping:\n- Kelas fund-loss (direct/indirect/none):\n- 8 pertanyaan gerbang semua ya:\n",
        "verdict.md": "# Vonis + tutup ronde (tahap 8-9)\n\n- Terbukti / Mati / Belum:\n- Artefak + sha256:\n- Laporan/format venue:\n- Kredensial/objek uji dicabut:\n- Buku hasil dicatat:\n",
    }
    for name, text in files.items():
        p = d / name
        if not p.exists():
            p.write_text(text)
    print(
        f"workspace siap: {d} (triage, scope, canary, surface, discovery, checklist, validation, verdict, evidence/)"
    )


def checklist(args):
    if args.maks < 0:
        raise ValueError("--maks harus nol atau lebih")
    lines = [
        l.strip()
        for l in pathlib.Path(args.methods).read_text().splitlines()
        if l.strip()
    ]
    kata = [k.lower() for k in args.kata.split(",") if k.strip()]
    scored = sorted(lines, key=lambda l: -sum(k in l.lower() for k in kata))
    pilih, sisa = scored[: args.maks], scored[args.maks :]
    print(f"# Subset {len(pilih)}/{len(lines)} metode (skor kata permukaan)")
    for l in pilih:
        print(f"- [ ] {l} | status: belum | bukti: ")
    print(f"\nTidak terpilih: {len(sisa)} metode (bukan vonis bersih)")


def artefak(args):
    p = pathlib.Path(args.path)
    digest = hashlib.sha256()
    size = 0
    with p.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
            size += len(chunk)
    print(f"path={p} bytes={size} sha256={digest.hexdigest()}")


def self_test():
    with tempfile.TemporaryDirectory() as td:
        d = pathlib.Path(td) / "hunt"
        init(argparse.Namespace(dir=str(d), program="Contoh"))
        assert (
            all(
                (d / n).exists()
                for n in (
                    "triage.md",
                    "scope.md",
                    "canary.md",
                    "surface.md",
                    "discovery.md",
                    "checklist.md",
                    "validation.md",
                    "verdict.md",
                )
            )
            and (d / "evidence").is_dir()
        )
        m = pathlib.Path(td) / "m.txt"
        m.write_text("oracle stale\nakses kontrol\nrounding\n")
        checklist(argparse.Namespace(methods=str(m), maks=2, kata="oracle,akses"))
        artefak(argparse.Namespace(path=str(m)))
        try:
            checklist(argparse.Namespace(methods=str(m), maks=-1, kata=""))
        except ValueError:
            pass
        else:
            raise AssertionError("maks negatif harus ditolak")
    print("SELF-TEST OK hunt.py")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("init")
    a.add_argument("dir")
    a.add_argument("--program", default="program")
    a.set_defaults(fn=init)
    a = sub.add_parser("checklist")
    a.add_argument("methods")
    a.add_argument("--maks", type=int, default=40)
    a.add_argument("--kata", default="")
    a.set_defaults(fn=checklist)
    a = sub.add_parser("artefak")
    a.add_argument("path")
    a.set_defaults(fn=artefak)
    a = sub.add_parser("self-test")
    a.set_defaults(fn=lambda _: self_test())
    args = ap.parse_args()
    args.fn(args)
