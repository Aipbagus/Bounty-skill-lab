#!/usr/bin/env python3
"""Skor program dari JSON lokal: reward, fee, crowd, scope, umur delta."""
import argparse, json, pathlib, tempfile

def score(p):
    reward = float(p.get("reward_max", 0)); fee = float(p.get("fee", 0))
    crowd = float(p.get("crowd", 0)); fresh = float(p.get("fresh_days", 999))
    scope = float(p.get("scope_units", 0))
    return round((reward / (1 + crowd)) * (1.5 if fresh <= 7 else 1.0) * (1 + min(scope, 20)/20) - fee, 2)

def rank(path):
    rows = json.loads(pathlib.Path(path).read_text())
    return sorted(({"name": p.get("name","?"), "score": score(p)} for p in rows),
                  key=lambda r: -r["score"])

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("path", nargs="?"); ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td)/"prog.json"
            p.write_text(json.dumps([{"name":"A","reward_max":1000,"crowd":9},
                                     {"name":"B","reward_max":1000,"crowd":1,"fresh_days":2,"scope_units":10}]))
            assert rank(p)[0]["name"] == "B"
        print("SELF-TEST OK radar.py"); return
    for r in rank(a.path): print(f"{r['score']:>10}  {r['name']}")
    print("Skor = urutan gali, bukan janji bayaran. Verifikasi listing resmi dulu.")

if __name__ == "__main__": main()
