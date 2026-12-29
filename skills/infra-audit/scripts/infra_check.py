#!/usr/bin/env python3
"""Cek lokal workflow CI / zona DNS sebagai teks: trigger, permission, pin action."""
import argparse, pathlib, re, tempfile

def check(path):
    t = pathlib.Path(path).read_text(errors="replace")
    uses = re.findall(r"uses:\s*(\S+)", t)
    return {"triggers": re.findall(r"^\s*(push|pull_request|pull_request_target|workflow_dispatch|schedule):", t, re.M),
            "permissions_lines": [l.strip() for l in t.splitlines() if "permissions:" in l],
            "actions": uses,
            "actions_unpinned": [u for u in uses if not re.search(r"@[0-9a-f]{40}$", u)],
            "dns_records": re.findall(r"^\S+\s+\d+\s+IN\s+(A|AAAA|CNAME|MX|TXT)\s+\S+", t, re.M)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("path", nargs="?"); ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td)/"ci.yml"
            p.write_text("on:\n  pull_request_target:\npermissions: write-all\njobs:\n  b:\n    steps:\n      - uses: actions/checkout@v4\n")
            r = check(p); assert "pull_request_target" in r["triggers"] and r["actions_unpinned"]
        print("SELF-TEST OK infra_check.py"); return
    r = check(a.path)
    for k, v in r.items(): print(f"{k}: {v}")
    print("Lead saja: buktikan dampak di repo canary sendiri sebelum vonis.")

if __name__ == "__main__": main()
