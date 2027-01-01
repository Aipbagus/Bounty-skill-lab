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
FUNC_START = re.compile(r"\bfunction\s+(\w+)\s*\(")


def without_comments_and_strings(source):
    output = list(source)
    index = 0
    quote = None
    while index < len(source):
        char = source[index]
        if quote:
            if char != "\n":
                output[index] = " "
            if char == "\\":
                if index + 1 < len(source) and source[index + 1] != "\n":
                    output[index + 1] = " "
                index += 2
                continue
            if char == quote:
                quote = None
            index += 1
            continue
        if char in ("'", '"'):
            quote = char
            index += 1
            continue
        if source.startswith("//", index):
            end = source.find("\n", index)
            end = len(source) if end == -1 else end
            output[index:end] = " " * (end - index)
            index = end
            continue
        if source.startswith("/*", index):
            end = source.find("*/", index + 2)
            end = len(source) if end == -1 else end + 2
            for position in range(index, end):
                if source[position] != "\n":
                    output[position] = " "
            index = end
            continue
        index += 1
    return "".join(output)


def functions_in(source):
    functions = []
    for match in FUNC_START.finditer(source):
        depth = 1
        closing = match.end()
        while closing < len(source) and depth:
            if source[closing] == "(":
                depth += 1
            elif source[closing] == ")":
                depth -= 1
            closing += 1
        if depth:
            continue

        terminator = closing
        while terminator < len(source) and source[terminator] not in "{;":
            terminator += 1
        functions.append(
            {
                "start": match.start(),
                "name": match.group(1),
                "visibility": " ".join(source[closing:terminator].split()),
            }
        )
    return functions


def scan(root):
    leads, funcs = [], []
    for p in sorted(pathlib.Path(root).rglob("*.sol")):
        source = p.read_text(errors="replace")
        clean = without_comments_and_strings(source)
        lines = source.splitlines()
        for function in functions_in(clean):
            line_number = clean.count("\n", 0, function["start"]) + 1
            funcs.append(
                {
                    "file": str(p),
                    "line": line_number,
                    "name": function["name"],
                    "visibility": function["visibility"],
                }
            )
        for name, pattern in PATTERNS.items():
            for match in re.finditer(pattern, clean):
                line_number = clean.count("\n", 0, match.start()) + 1
                line = lines[line_number - 1] if line_number <= len(lines) else ""
                leads.append(
                    {
                        "file": str(p),
                        "line": line_number,
                        "pattern": name,
                        "text": line.strip()[:160],
                    }
                )
    return {"functions": funcs, "leads": leads}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "A.sol"
            p.write_text(
                "contract A {\n"
                "  // tx.origin is mentioned in this comment only\n"
                '  string constant note = "tx.origin";\n'
                "  function mint(\n"
                "    uint x\n"
                "  ) external {\n"
                '    msg.sender.call{value:x}("");\n'
                "  }\n"
                "  function acceptsCallback(function(uint, address) external cb) public view returns (bool) {\n"
                "    return true;\n"
                "  }\n"
                "}\n"
            )
            r = scan(td)
            assert [function["name"] for function in r["functions"]] == [
                "mint",
                "acceptsCallback",
            ]
            assert r["functions"][1]["visibility"] == "public view returns (bool)"
            assert not any(l["pattern"] == "tx-origin" for l in r["leads"])
            assert any(l["pattern"] == "external-call" for l in r["leads"]), r
        print("SELF-TEST OK web3_scan.py")
        return
    if not a.path:
        ap.error("path wajib diisi kecuali saat menjalankan --self-test")
    r = scan(a.path)
    if a.json:
        print(json.dumps(r, indent=2))
        return
    print(
        f"fungsi={len(r['functions'])} lead={len(r['leads'])} (lead != temuan; buktikan fork + kontrol negatif)"
    )
    for l in r["leads"]:
        print(f"{l['file']}:{l['line']} [{l['pattern']}] {l['text']}")


if __name__ == "__main__":
    main()
