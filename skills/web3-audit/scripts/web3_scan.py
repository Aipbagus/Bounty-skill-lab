#!/usr/bin/env python3
"""Pindai lokal source Solidity: inventaris fungsi + titik curiga (lead, bukan vonis)."""
import argparse, json, pathlib, re, tempfile

PATTERNS = {
 "external-call": r"\.call\s*[({]|\.delegatecall\s*[({]|\.staticcall\s*[({]",
 "tx-origin": r"tx\.origin",
 "selfdestruct": r"selfdestruct\s*\(",
 "unchecked-block": r"unchecked\s*\{",
 "assembly": r"assembly\s*\{",
 "block-timestamp": r"block\.timestamp",
 "transfer-send": r"\.(transfer|send)\s*\(",
}
FUNC = re.compile(r"function\s+(\w+)\s*\(([^)]*)\)\s*([^{;]*)")

def scan(root):
    leads, funcs = [], []
    for p in sorted(pathlib.Path(root).rglob("*.sol")):
        for i, line in enumerate(p.read_text(errors="replace").splitlines(), 1):
            m = FUNC.search(line)
            if m: funcs.append({"file": str(p), "line": i, "name": m.group(1), "visibility": m.group(3).strip()})
            for name, pat in PATTERNS.items():
                if re.search(pat, line):
                    leads.append({"file": str(p), "line": i, "pattern": name, "text": line.strip()[:160]})
    return {"functions": funcs, "leads": leads}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("path", nargs="?"); ap.add_argument("--json", action="store_true"); ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td)/"A.sol"
            p.write_text("contract A { function mint(uint x) external { msg.sender.call{value:x}(\"\"); } }\n")
            r = scan(td); assert r["functions"] and any(l["pattern"]=="external-call" for l in r["leads"]), r
        print("SELF-TEST OK web3_scan.py"); return
    r = scan(a.path)
    if a.json: print(json.dumps(r, indent=2)); return
    print(f"fungsi={len(r['functions'])} lead={len(r['leads'])} (lead != temuan; buktikan fork + kontrol negatif)")
    for l in r["leads"]: print(f"{l['file']}:{l['line']} [{l['pattern']}] {l['text']}")

if __name__ == "__main__": main()
