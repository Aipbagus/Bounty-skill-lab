#!/usr/bin/env python3
"""Inventaris endpoint dari OpenAPI JSON / HAR lokal. Tanpa jaringan."""

import argparse, json, pathlib, tempfile
from urllib.parse import urlsplit


def from_openapi(doc):
    if not isinstance(doc, dict):
        raise ValueError("Dokumen OpenAPI harus berupa object JSON")
    out = []
    for path, ops in (doc.get("paths") or {}).items():
        for method, op in (ops or {}).items():
            if method.lower() in ("get", "post", "put", "patch", "delete"):
                operation = op or {}
                security = operation.get("security", doc.get("security", []))
                out.append(
                    {
                        "method": method.upper(),
                        "path": path,
                        "auth": bool(security),
                        "summary": operation.get("summary", ""),
                    }
                )
    return out


def from_har(doc):
    if not isinstance(doc, dict):
        raise ValueError("Dokumen HAR harus berupa object JSON")
    out = []
    for e in doc.get("log", {}).get("entries", []):
        r = e.get("request", {})
        headers = {
            str(h.get("name") or "").lower()
            for h in (r.get("headers") or [])
            if isinstance(h, dict)
        }
        auth_evidence = sorted(
            headers
            & {"authorization", "cookie", "x-api-key", "api-key", "x-auth-token"}
        )
        url = urlsplit(r.get("url") or "")
        out.append(
            {
                "method": r.get("method", ""),
                "path": url.path or r.get("url", ""),
                "auth": bool(auth_evidence),
                "auth_evidence": auth_evidence,
                "summary": "",
            }
        )
    return out


def inventory(path):
    doc = json.loads(pathlib.Path(path).read_text())
    return from_har(doc) if "log" in doc else from_openapi(doc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "api.json"
            p.write_text(
                json.dumps(
                    {
                        "security": [{"type": "http", "scheme": "bearer"}],
                        "paths": {
                            "/users/{id}": {
                                "get": {"summary": "satu user"},
                                "post": {
                                    "summary": "public",
                                    "security": [],
                                },
                            }
                        },
                    }
                )
            )
            r = inventory(p)
            assert r[0]["auth"] and not r[1]["auth"]
            p.write_text(
                json.dumps(
                    {
                        "log": {
                            "entries": [
                                {
                                    "request": {
                                        "method": "GET",
                                        "url": "https://example.invalid/path?q=1",
                                        "headers": [{"name": "Cookie", "value": "x"}],
                                    }
                                }
                            ]
                        }
                    }
                )
            )
            r = inventory(p)
            assert r[0]["path"] == "/path" and r[0]["auth_evidence"] == ["cookie"]
        print("SELF-TEST OK api_inventory.py")
        return
    if not a.path:
        ap.error("path wajib diisi kecuali saat menjalankan --self-test")
    r = inventory(a.path)
    if a.json:
        print(json.dumps(r, indent=2))
        return
    print(f"endpoint={len(r)} tanpa-auth-tertulis={sum(1 for x in r if not x['auth'])}")
    for x in r:
        print(
            f"{x['method']:6} {x['path']}  auth={'ya' if x['auth'] else 'tidak-tertulis'}  {x['summary']}"
        )


if __name__ == "__main__":
    main()
