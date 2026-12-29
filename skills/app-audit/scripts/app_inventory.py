#!/usr/bin/env python3
"""Inventaris lokal aplikasi: AndroidManifest, package.json, hitung berkas."""
import argparse, collections, json, pathlib, re, tempfile

def inventory(root):
    root = pathlib.Path(root); ext = collections.Counter(); perms, exported, deps = [], [], {}
    for p in root.rglob("*"):
        if p.is_file(): ext[p.suffix or "(tanpa)"] += 1
    for p in root.rglob("AndroidManifest.xml"):
        t = p.read_text(errors="replace")
        perms += re.findall(r'uses-permission[^>]*android:name="([^"]+)"', t)
        exported += re.findall(r'android:exported="true"', t)
    for p in root.rglob("package.json"):
        try:
            d = json.loads(p.read_text()); deps.update(d.get("dependencies",{})); deps.update(d.get("devDependencies",{}))
        except Exception: pass
    return {"extensions": dict(ext.most_common()), "permissions": sorted(set(perms)),
            "exported_true_count": len(exported), "dependencies": deps}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("path", nargs="?"); ap.add_argument("--json", action="store_true"); ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            pathlib.Path(td,"AndroidManifest.xml").write_text('<manifest><uses-permission android:name="android.permission.CAMERA"/><activity android:exported="true"/></manifest>')
            pathlib.Path(td,"package.json").write_text('{"dependencies":{"electron":"1.0.0"}}')
            r = inventory(td); assert r["permissions"] and r["exported_true_count"]==1 and "electron" in r["dependencies"]
        print("SELF-TEST OK app_inventory.py"); return
    r = inventory(a.path)
    print(json.dumps(r, indent=2) if a.json else
          f"ekstensi={r['extensions']}\npermission={r['permissions']}\nexported=true: {r['exported_true_count']}\ndependensi={len(r['dependencies'])}")

if __name__ == "__main__": main()
