#!/usr/bin/env python3
"""Alat alur hunt: init workspace, subset checklist, hash artefak. Lokal saja."""
import argparse, hashlib, pathlib, sys, tempfile

def init(args):
    d = pathlib.Path(args.dir); (d/"evidence").mkdir(parents=True, exist_ok=True)
    files = {
      "scope.md": f"# Scope — {args.program}\n\n## In-scope\n- \n\n## Out-of-scope\n- \n\n## Impacts in scope\n- \n\n## Exclusion / fee / KYC / aturan laporan AI\n- \n",
      "surface.md": "# Permukaan\n\n| Unit | Jenis | Bisa diuji? | Catatan |\n|---|---|---|---|\n",
      "checklist.md": "# Checklist metode (subset maks 40)\n\n| Metode | Status | Bukti artefak / alasan |\n|---|---|---|\n",
      "verdict.md": "# Vonis\n\n- Terbukti / Mati / Belum:\n- Kontrol negatif:\n- Kelas fund-loss (direct/indirect/none):\n- Artefak:\n"}
    for name, text in files.items():
        p = d/name
        if not p.exists(): p.write_text(text)
    print(f"workspace siap: {d} (scope.md, surface.md, checklist.md, verdict.md, evidence/)")

def checklist(args):
    lines = [l.strip() for l in pathlib.Path(args.methods).read_text().splitlines() if l.strip()]
    kata = [k.lower() for k in args.kata.split(",") if k.strip()]
    scored = sorted(lines, key=lambda l: -sum(k in l.lower() for k in kata))
    pilih, sisa = scored[:args.maks], scored[args.maks:]
    print(f"# Subset {len(pilih)}/{len(lines)} metode (skor kata permukaan)")
    for l in pilih: print(f"- [ ] {l} | status: belum | bukti: ")
    print(f"\nTidak terpilih: {len(sisa)} metode (bukan vonis bersih)")

def artefak(args):
    p = pathlib.Path(args.path); data = p.read_bytes()
    print(f"path={p} bytes={len(data)} sha256={hashlib.sha256(data).hexdigest()}")

def self_test():
    with tempfile.TemporaryDirectory() as td:
        d = pathlib.Path(td)/"hunt"
        init(argparse.Namespace(dir=str(d), program="Contoh"))
        assert (d/"scope.md").exists() and (d/"evidence").is_dir()
        m = pathlib.Path(td)/"m.txt"; m.write_text("oracle stale\nakses kontrol\nrounding\n")
        checklist(argparse.Namespace(methods=str(m), maks=2, kata="oracle,akses"))
        artefak(argparse.Namespace(path=str(m)))
    print("SELF-TEST OK hunt.py")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("init"); a.add_argument("dir"); a.add_argument("--program", default="program"); a.set_defaults(fn=init)
    a = sub.add_parser("checklist"); a.add_argument("methods"); a.add_argument("--maks", type=int, default=40); a.add_argument("--kata", default=""); a.set_defaults(fn=checklist)
    a = sub.add_parser("artefak"); a.add_argument("path"); a.set_defaults(fn=artefak)
    a = sub.add_parser("self-test"); a.set_defaults(fn=lambda _: self_test())
    args = ap.parse_args(); args.fn(args)
