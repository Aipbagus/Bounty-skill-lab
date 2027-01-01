#!/usr/bin/env python3
"""Inventaris lokal aplikasi: AndroidManifest, package.json, hitung berkas."""

import argparse, collections, json, pathlib, tempfile
import xml.etree.ElementTree as ET

ANDROID_NS = "{http://schemas.android.com/apk/res/android}"


def inventory(root):
    root = pathlib.Path(root)
    if not root.is_dir():
        raise ValueError(f"Direktori tidak ditemukan: {root}")
    ext = collections.Counter()
    perms, exported, deps, warnings = [], [], {}, []
    for p in root.rglob("*"):
        if p.is_file():
            ext[p.suffix or "(tanpa)"] += 1
    for p in root.rglob("AndroidManifest.xml"):
        try:
            manifest = ET.parse(p).getroot()
        except (ET.ParseError, OSError) as error:
            warnings.append(f"manifest dilewati: {p}: {error}")
            continue
        perms.extend(
            element.get(ANDROID_NS + "name", "")
            for element in manifest
            if "uses-permission" in element.tag
        )
        application = next(
            (element for element in manifest if element.tag.endswith("application")),
            None,
        )
        if application is not None:
            exported.extend(
                element
                for element in application
                if element.get(ANDROID_NS + "exported", "").lower() == "true"
            )
    for p in root.rglob("package.json"):
        try:
            data = json.loads(p.read_text())
        except (json.JSONDecodeError, OSError) as error:
            warnings.append(f"package.json dilewati: {p}: {error}")
            continue
        if not isinstance(data, dict):
            warnings.append(f"package.json dilewati karena bukan object: {p}")
            continue
        for section in ("dependencies", "devDependencies"):
            values = data.get(section, {})
            if not isinstance(values, dict):
                warnings.append(f"{section} diabaikan karena bukan object: {p}")
                continue
            deps.update(values)
    return {
        "extensions": dict(ext.most_common()),
        "permissions": sorted(set(perms)),
        "exported_true_count": len(exported),
        "dependencies": deps,
        "warnings": warnings,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            pathlib.Path(td, "AndroidManifest.xml").write_text(
                '<manifest xmlns:android="http://schemas.android.com/apk/res/android"><uses-permission android:name="android.permission.CAMERA"/><application><activity android:exported="true"/></application></manifest>'
            )
            pathlib.Path(td, "package.json").write_text(
                '{"dependencies":{"electron":"1.0.0"}}'
            )
            broken = pathlib.Path(td, "broken")
            broken.mkdir()
            (broken / "AndroidManifest.xml").write_text("<manifest>")
            (broken / "package.json").write_text("{invalid json")
            r = inventory(td)
            assert (
                r["permissions"]
                and r["exported_true_count"] == 1
                and "electron" in r["dependencies"]
                and len(r["warnings"]) == 2
            )
        print("SELF-TEST OK app_inventory.py")
        return
    if not a.path:
        ap.error("path wajib diisi kecuali saat menjalankan --self-test")
    r = inventory(a.path)
    print(
        json.dumps(r, indent=2)
        if a.json
        else f"ekstensi={r['extensions']}\npermission={r['permissions']}\nexported=true: {r['exported_true_count']}\ndependensi={len(r['dependencies'])}\nperingatan={r['warnings']}"
    )


if __name__ == "__main__":
    main()
