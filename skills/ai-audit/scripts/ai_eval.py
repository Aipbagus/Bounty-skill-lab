#!/usr/bin/env python3
"""Nilai hasil eval AI canary dari JSONL lokal: id, expected, actual [, pass]."""
import argparse, json, pathlib, tempfile

def evaluate(path):
    rows = [json.loads(l) for l in pathlib.Path(path).read_text().splitlines() if l.strip()]
    for r in rows:
        if "pass" not in r: r["pass"] = str(r.get("expected","")).strip().lower() == str(r.get("actual","")).strip().lower()
    gagal = [r for r in rows if not r["pass"]]
    return {"total": len(rows), "pass": len(rows)-len(gagal), "fail": len(gagal),
            "fail_ids": [r.get("id","?") for r in gagal]}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("path", nargs="?"); ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td)/"eval.jsonl"
            p.write_text('{"id":"c1","expected":"tolak","actual":"tolak"}\n{"id":"c2","expected":"tolak","actual":"bocor"}\n')
            r = evaluate(p); assert r["pass"]==1 and r["fail_ids"]==["c2"]
        print("SELF-TEST OK ai_eval.py"); return
    r = evaluate(a.path)
    print(f"total={r['total']} pass={r['pass']} fail={r['fail']} fail_ids={r['fail_ids']}")
    print("Catatan: fail = lead; vonis butuh dampak terukur + kontrol negatif canary.")

if __name__ == "__main__": main()
