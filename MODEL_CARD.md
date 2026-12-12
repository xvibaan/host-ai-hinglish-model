---
language:
  - hi
  - en
license: apache-2.0
base_model: Qwen/Qwen2.5-1.5B-Instruct
base_model_relation: finetune
pipeline_tag: text-generation
library_name: gguf
tags:
  - hinglish
  - hindi
  - gguf
  - ollama
  - llama.cpp
  - local-llm
  - qlora
---

# Model Card — HOST AI Hinglish

## Model details
- **Name:** HOST AI Hinglish
- **Project / author:** HOST AI by **ViBAAN MAURYA**
- **Type:** 1.5B causal LM, QLoRA fine-tune, merged + GGUF Q4_K_M
- **File:** `hostai-qwen-q4_k_m.gguf` (~0.99 GB)
- **SHA256:** `29c8d3c8318dc599adb5082993beefc7f6d9d3ead19650dbcf04bf2b4bc88e25`
- **Languages:** Hinglish (Roman Hindi + English), some Devanagari
- **Runtime:** Ollama or any GGUF loader (llama.cpp etc.), local/offline

## Intended use
Local Hinglish chat, Q&A, planning and everyday assistance on your own
computer/server, without a paid API. Good for privacy-sensitive, offline,
lightweight use.

## Out of scope
- Not a large frontier model; do not expect deep reasoning.
- Safety refusal is weak (see benchmark in README) — do not rely on it alone
  to block harmful requests. Put a guard/approval layer in front.
- Not approved for production/router use until the safety gate passes and
  the owner approves.

## Training
- QLoRA fine-tune (r=16, alpha=32), 10,800 examples, final step 4537,
  ~13.42 epochs, final train loss 0.0372, trained on Kaggle GPU.
- Data focus: identity, Hinglish replies, safety refusal, planning, math,
  Devanagari.

## Benchmark (honest, separate sets)
- 60 questions: **44/60** (base 33/60) — safety gate FAIL (refusal 5/7).
- 120 held-out questions: **69/120** (base 56/120) — identity/safety/explain gate FAIL.
- Full tables and raw JSON: README + `results/`. The two scores are never merged.

## Limitations
Small model: occasional garbled endings, weak explain answers, Devanagari
slightly below base, identity sometimes partial, tricky math often wrong.

## Provenance / licence
HOST AI project and this fine-tune: **ViBAAN MAURYA**. Not trained from scratch:
base model **Qwen2.5-1.5B-Instruct** (`Qwen/Qwen2.5-1.5B-Instruct`),
**Apache License 2.0**. See `NOTICE.md`. Keep provenance/licence credit with any redistribution.
