#!/usr/bin/env python3
"""Gerbang laporan: seksi wajib, placeholder, fund-loss, kontrol negatif."""

import argparse, pathlib, re, tempfile

REQUIRED = [
    "ringkasan",
    "dampak",
    "langkah reproduksi",
    "kontrol negatif",
    "fund-loss",
    "perbaikan",
]
SECTION_ALIASES = {
    "ringkasan": ("ringkasan", "summary"),
    "dampak": ("dampak", "impact"),
    "langkah reproduksi": ("langkah reproduksi", "reproduction steps"),
    "kontrol negatif": ("kontrol negatif", "negative control"),
    "perbaikan": ("perbaikan", "remediation", "fix"),
}
PLACEHOLDER = re.compile(r"\[ISI\]|TODO|XXX|<isi", re.I)


def check(path):
    t = pathlib.Path(path).read_text(errors="replace").lower()
    section_labels = set()
    for line in t.splitlines():
        label = re.sub(r"^\s{0,3}#{1,6}\s*", "", line).strip()
        label = re.sub(r"^\s*[-*]\s+", "", label)
        label = re.sub(r"^(?:\*\*|__)(.*?)(?:\*\*|__)$", r"\1", label).strip()
        label = re.sub(r"\s*#+\s*$", "", label).strip().rstrip(":").strip()
        if label:
            section_labels.add(re.sub(r"\s+", " ", label))
    fund_loss_values = {
        match.group(1).lower()
        for match in re.finditer(
            r"(?im)^\s*(?:[-*]\s*)?fund[- ]loss\s*:\s*(direct|indirect|none)\s*$",
            t,
        )
    }
    return {
        "missing_sections": [
            section
            for section, aliases in SECTION_ALIASES.items()
            if not any(alias in section_labels for alias in aliases)
        ]
        + (["fund-loss"] if len(fund_loss_values) != 1 else []),
        "placeholders": len(PLACEHOLDER.findall(t)),
        "fund_loss_class": (
            next(iter(fund_loss_values)) if len(fund_loss_values) == 1 else None
        ),
        "fund_loss_ambiguous": len(fund_loss_values) > 1,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "r.md"
            p.write_text(
                "# Ringkasan\n## Dampak\nfund-loss: indirect\n"
                "## Langkah reproduksi\n## Kontrol negatif\n## Perbaikan\n"
            )
            r = check(p)
            assert not r["missing_sections"] and r["fund_loss_class"] == "indirect"
            p.write_text(
                "Laporan ini membahas risiko direct dan indirect.\n"
                "# Ringkasan\n## Dampak\n## Langkah Reproduksi\n"
                "## Kontrol Negatif\n## Perbaikan\n"
            )
            r = check(p)
            assert r["missing_sections"] and r["fund_loss_class"] is None
            p.write_text(
                "# Ringkasan\n## Dampak\n## Fund-loss\n## Langkah Reproduksi\n"
                "## Kontrol Negatif\n## Perbaikan\n"
                "fund-loss: direct\nfund-loss: none\n"
            )
            r = check(p)
            assert r["fund_loss_ambiguous"] and r["fund_loss_class"] is None
            p.write_text(
                "# Summary\n## Impact\nfund-loss: none\n"
                "## Reproduction Steps\n## Negative Control\n## Remediation\n"
            )
            r = check(p)
            assert not r["missing_sections"] and r["fund_loss_class"] == "none"
            p.write_text(
                "**Summary**\n**Impact:**\nFund-loss: indirect\n"
                "Reproduction Steps:\nNegative Control:\nRemediation:\n"
            )
            r = check(p)
            assert not r["missing_sections"] and r["fund_loss_class"] == "indirect"
        print("SELF-TEST OK report_check.py")
        return
    if not a.path:
        ap.error("path wajib diisi kecuali saat menjalankan --self-test")
    r = check(a.path)
    print(r)
    raise SystemExit(
        0
        if not r["missing_sections"] and not r["placeholders"] and r["fund_loss_class"]
        else 1
    )


if __name__ == "__main__":
    main()
