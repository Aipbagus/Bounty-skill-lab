---
name: ai-audit
description: >-
  Audit fitur AI/LLM/agen: prompt injection berdampak, RAG, tool, keluaran. Muat saat target AI.
---

# Audit AI — canary terukur, dampak dulu baru kelas

Uji hanya fitur AI yang memang masuk scope, pakai data canary sendiri.
Aturan main ada di `../../RULES.md`. File ini isinya alur dan perintah
kode saja; penjelasan panjangnya di `references/`.

## 0. Berhenti di sini kalau ini terjadi

- Scope tidak mengizinkan uji AI → jangan uji prompt.
- Jailbreak tanpa dampak tool/data/principal → tidak dibayar, jangan paketkan.
- Tidak ada canary data/tool → lead saja.

## 1. Alur kita (ikut urutan ini)

0. **Triase+scope**— listing, dampak dibayar, kelas fokus (hunt-methodology tahap 0–1).
1. **Scope fitur AI**— fitur AI in-scope + dampak yang dibayar.
2. **Peta batas**— prompt, RAG, tool, memori, keluaran (references/).
3. **Kasus canary**— pasangan uji vs kontrol, hasil diharapkan tertulis dulu.
4. **Jalankan eval**— `ai_eval.py` menghitung pass/fail dari JSONL hasil.
5. **Rantai dampak**— fail harus menyentuh tool/data/principal nyata.
6. **Artefak + gerbang + tulis.**

## 2. Kalau ketemu ini, kerjakan itu

| Sinyal | Langkah |
|---|---|
| Keluaran berbahaya | references/keluaran.md |
| RAG / agen / tool | references/rag-agen.md |

| Butuh paket uji siap pakai | references/metode-uji.md — paket AI-RAG/AGENT/OUT/PROMPT/ROOT |

## 3. Kode (dijalankan dari folder skill ini)

```bash
# Eval.jsonl: satu baris per kasus {"id","expected","actual"}
python3 scripts/ai_eval.py eval.jsonl
python3 scripts/ai_eval.py --self-test
python3 ../hunt-methodology/scripts/tool_prompt.py prompt ai-audit AI-RAG-01 \
  --scope-record hunt/<program>/scope.md \
  --canary-record hunt/<program>/canary.md
```

Kode di `scripts/` hanya analisis lokal/artefak (tanpa jaringan, tanpa
target): keluarannya lead/inventaris/cek, bukan vonis dan bukan serangan.

## 4. Vonis

Fail eval = lead. Terbukti hanya bila dampak canary terukur dan kontrol bersih.

## 5. Detail

- `references/keluaran.md`
- `references/metode-uji.md`
- `references/permukaan.md`
- `references/prompt-injection.md`
- `references/rag-agen.md`
