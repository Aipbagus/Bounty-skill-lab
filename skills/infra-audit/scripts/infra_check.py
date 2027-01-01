#!/usr/bin/env python3
"""Cek lokal workflow CI / zona DNS sebagai teks: trigger, permission, pin action."""

import argparse, pathlib, re, tempfile


def check(path):
    lines = [
        line
        for line in pathlib.Path(path).read_text(errors="replace").splitlines()
        if not line.lstrip().startswith("#")
    ]
    t = "\n".join(lines)
    uses = re.findall(r"^\s*-\s*uses:\s*([^\s#]+)", t, re.M)
    return {
        "triggers": re.findall(
            r"^\s{2,}(push|pull_request|pull_request_target|workflow_dispatch|schedule)\s*:",
            t,
            re.M,
        ),
        "permissions_lines": [
            match.group(1).strip()
            for match in re.finditer(r"^\s*permissions\s*:\s*(.*)$", t, re.M)
        ],
        "actions": uses,
        "actions_unpinned": [u for u in uses if not re.search(r"@[0-9a-f]{40}$", u)],
        "dns_records": re.findall(
            r"^\s*[^;\s]+\s+\d+\s+IN\s+(A|AAAA|CNAME|MX|TXT)\s+\S+\s*$",
            t,
            re.M,
        ),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "ci.yml"
            p.write_text(
                "# pull_request_target:\non:\n  pull_request_target:\npermissions: write-all\njobs:\n  b:\n    steps:\n      - uses: actions/checkout@v4 # latest\n"
            )
            r = check(p)
            assert "pull_request_target" in r["triggers"] and r["actions_unpinned"]
            assert r["actions"] == ["actions/checkout@v4"]
        print("SELF-TEST OK infra_check.py")
        return
    if not a.path:
        ap.error("path wajib diisi kecuali saat menjalankan --self-test")
    r = check(a.path)
    for k, v in r.items():
        print(f"{k}: {v}")
    print("Lead saja: buktikan dampak di repo canary sendiri sebelum vonis.")


if __name__ == "__main__":
    main()
