#!/usr/bin/env python3
"""Inventaris endpoint dari OpenAPI JSON / HAR lokal. Tanpa jaringan."""
import argparse, json, pathlib, tempfile

def from_openapi(doc):
    out = []
    for path, ops in (doc.get("paths") or {}).items():
        for method, op in (ops or {}).items():
            if method.lower() in ("get","post","put","patch","delete"):
                out.append({"method": method.upper(), "path": path,
                            "auth": bool((op or {}).get("security") or doc.get("security")),
                            "summary": (op or {}).get("summary","")})
    return out

def from_har(doc):
    out = []
    for e in doc.get("log",{}).get("entries",[]):
        r = e.get("request",{})
        out.append({"method": r.get("method",""), "path": r.get("url",""),
                    "auth": any(h.get("name","").lower()=="authorization" for h in r.get("headers",[])), "summary":""})
    return out

def inventory(path):
    doc = json.loads(pathlib.Path(path).read_text())
    return from_har(doc) if "log" in doc else from_openapi(doc)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("path", nargs="?"); ap.add_argument("--json", action="store_true"); ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td)/"api.json"
            p.write_text(json.dumps({"paths":{"/users/{id}":{"get":{"summary":"satu user"}}}}))
            r = inventory(p); assert r and r[0]["method"]=="GET" and not r[0]["auth"]
        print("SELF-TEST OK api_inventory.py"); return
    r = inventory(a.path)
    if a.json: print(json.dumps(r, indent=2)); return
    print(f"endpoint={len(r)} tanpa-auth-tertulis={sum(1 for x in r if not x['auth'])}")
    for x in r: print(f"{x['method']:6} {x['path']}  auth={'ya' if x['auth'] else 'tidak-tertulis'}  {x['summary']}")

if __name__ == "__main__": main()
