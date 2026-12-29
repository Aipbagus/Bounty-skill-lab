#!/usr/bin/env python3
"""Gerbang laporan: seksi wajib, placeholder, fund-loss, kontrol negatif."""
import argparse, pathlib, re, tempfile

REQUIRED = ["ringkasan", "dampak", "langkah reproduksi", "kontrol negatif", "fund-loss", "perbaikan"]
PLACEHOLDER = re.compile(r"\[ISI\]|TODO|XXX|<isi", re.I)

def check(path):
    t = pathlib.Path(path).read_text(errors="replace").lower()
    return {"missing_sections": [s for s in REQUIRED if s not in t],
            "placeholders": len(PLACEHOLDER.findall(t)),
            "fund_loss_class": next((c for c in ("indirect","direct","none") if re.search(r"\b"+c+r"\b", t)), None)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("path", nargs="?"); ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td)/"r.md"
            p.write_text("# Ringkasan\n## Dampak\nfund-loss: indirect\n## Langkah reproduksi\n## Kontrol negatif\n## Perbaikan\n")
            r = check(p); assert not r["missing_sections"] and r["fund_loss_class"]=="indirect"
        print("SELF-TEST OK report_check.py"); return
    r = check(a.path); print(r)
    raise SystemExit(0 if not r["missing_sections"] and not r["placeholders"] and r["fund_loss_class"] else 1)

if __name__ == "__main__": main()
