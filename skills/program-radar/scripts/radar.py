#!/usr/bin/env python3
"""Skor program dari JSON lokal: reward, fee, crowd, scope, umur delta."""

import argparse, json, math, pathlib, tempfile


def numeric(program, key, default):
    try:
        value = float(program.get(key, default))
    except (TypeError, ValueError) as error:
        raise ValueError(f"{key} harus angka: {program.get(key)!r}") from error
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{key} harus angka finite non-negatif: {value!r}")
    return value


def score(p):
    if not isinstance(p, dict):
        raise ValueError("Setiap program harus berupa object JSON")
    reward = numeric(p, "reward_max", 0)
    fee = numeric(p, "fee", 0)
    crowd = numeric(p, "crowd", 0)
    fresh = numeric(p, "fresh_days", 999)
    scope = numeric(p, "scope_units", 0)
    return round(
        (reward / (1 + crowd))
        * (1.5 if fresh <= 7 else 1.0)
        * (1 + min(scope, 20) / 20)
        - fee,
        2,
    )


def rank(path):
    rows = json.loads(pathlib.Path(path).read_text())
    if not isinstance(rows, list):
        raise ValueError("Input radar harus berupa array JSON")
    return sorted(
        ({"name": p.get("name", "?"), "score": score(p)} for p in rows),
        key=lambda r: -r["score"],
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "prog.json"
            p.write_text(
                json.dumps(
                    [
                        {"name": "A", "reward_max": 1000, "crowd": 9},
                        {
                            "name": "B",
                            "reward_max": 1000,
                            "crowd": 1,
                            "fresh_days": 2,
                            "scope_units": 10,
                        },
                    ]
                )
            )
            assert rank(p)[0]["name"] == "B"
            p.write_text('[{"name":"bad","crowd":-1}]')
            try:
                rank(p)
            except ValueError:
                pass
            else:
                raise AssertionError("crowd negatif harus ditolak")
        print("SELF-TEST OK radar.py")
        return
    if not a.path:
        ap.error("path wajib diisi kecuali saat menjalankan --self-test")
    for r in rank(a.path):
        print(f"{r['score']:>10}  {r['name']}")
    print("Skor = urutan gali, bukan janji bayaran. Verifikasi listing resmi dulu.")


if __name__ == "__main__":
    main()
