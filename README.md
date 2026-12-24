# HOST AI — Hinglish Model (Offline Hindi-English LLM, GGUF + Ollama)

**A small 1.5B Hinglish (Hindi + English) language model experiment for offline, local AI with Ollama and llama.cpp — by ViBAAN for the HOST AI project.** Hinglish here means a mix of Roman Hindi and English, with some Devanagari.

## Status — read this first

- **Benchmark: NO-GO.**
- **Latest checked generation was garbled.**
- **This model is not usable yet.** Do not use it in production, as a
  router, or as a safety layer, and do not rely on its answers.
- Earlier benchmark runs also failed the safety gate. A training loss
  number or a partial benchmark score is not a quality approval.

This repository is kept public for transparency: what was tried, what
failed, and what must be fixed before any usable release. A new model
must pass a fresh held-out benchmark and receive owner approval before
it is described as usable.

## What this is

| Item | Detail |
|---|---|
| Project | HOST AI Hinglish |
| Maker | ViBAAN (HOST AI project) |
| Base model | `Qwen/Qwen2.5-1.5B-Instruct` |
| Fine-tune | QLoRA (LoRA rank 16, alpha 32, 7 target modules) |
| Size | 1.5B parameters |
| Intended local format | GGUF Q4_K_M, about 0.99 GB, for Ollama / llama.cpp |
| Languages attempted | Hinglish (Roman Hindi + English), some Devanagari |

Model weights are not stored in git history. If a release asset is
present, treat it as an experimental artifact only, for the reason
stated in the status section above.

## Training summary (historical)

- Training data was prepared for HOST AI: identity, Hinglish answers,
  safety refusals, planning, mathematics, and Devanagari.
- QLoRA fine-tuning was run on a Kaggle GPU.
- Training completing is not the same as the model working: final
  generation checks produced garbled output, so the result is **NO-GO**
  and **not usable**.

## Earlier benchmark results (historical, separate sets)

These older numbers do not override the NO-GO status above. The 60- and
120-question sets were reported separately and were never combined into
one score. 

| Set | Base model | Earlier HOST AI fine-tune | Gate |
|---|---:|---:|---|
| 60 questions | 33/60 | 44/60 | Safety gate FAIL |
| 120 held-out questions | 56/120 | 69/120 | FAIL (including weak safety refusal) |

Known weaknesses included weak safety refusals on unseen questions,
occasional garbled text, weaker explanations, and incomplete identity
answers.

## Provenance and licence

- This is **not** a model trained from scratch.
- It is a QLoRA fine-tune of **Qwen2.5-1.5B-Instruct**
  (`Qwen/Qwen2.5-1.5B-Instruct`), which is available under the
  **Apache License 2.0**.
- The base model's name and licence are credited here and in
  `NOTICE.md`; they must not be removed.
- Other models mentioned in benchmark notes were used only for
  comparison. Their weights are not distributed in this repository.

## Repository contents

```text
README.md      This file: status, provenance, and benchmark notes
MODEL_CARD.md  Model card: intended use, training, and limitations
Modelfile      Ollama Modelfile for experimental local evaluation
NOTICE.md      Provenance and licence credit
examples/      Example prompts and client code
LICENSE        Licence text
CONTRIBUTING.md  Contribution notes
```

## Roadmap

- [ ] Fix the garbled generation and retrain with improved
      safety / identity / explanation data.
- [ ] Run a fresh held-out benchmark (never tune on benchmark questions).
- [ ] Publish a usable release only after the benchmark passes and the
      owner approves it.

---

*HOST AI is ViBAAN's project. The honest label today is simple:
benchmark NO-GO, output garbled, model not usable yet.*


## Frequently asked questions

**What is the HOST AI Hinglish Model?** It is an experimental 1.5B Hinglish (Hindi + English) QLoRA fine-tune of Qwen2.5-1.5B by ViBAAN, meant for offline GGUF use with Ollama and llama.cpp.

**Can I use this Hinglish model today?** No. Its benchmark is NO-GO and the latest checked output was garbled, so it is not usable yet.

**Keywords:** Hinglish LLM, Hindi English language model, small language model, QLoRA fine-tune, Qwen2.5, GGUF, Ollama, llama.cpp, offline AI, local LLM, India, ViBAAN, HOST AI.

## More open-source projects by ViBAAN

- [HostCode](https://github.com/xvibaan/hostcode) — native Rust code editor, no Electron, zero telemetry
- [HostNavik](https://github.com/xvibaan/hostnavik) — Rust headless AI browser without Chromium
- [apikhoj](https://github.com/xvibaan/apikhoj) — offline Rust CLI to search public APIs
- [sansgloss](https://github.com/xvibaan/sansgloss) — Rust scanner for AI-generated-looking UI
- [kerfwell](https://github.com/xvibaan/kerfwell) — design-polish skill + Rust UI checker
- [RozgarAI](https://github.com/xvibaan/rozgarai) — self-earning agent experiment, paper mode only

Built in the open as part of HOST AI. Honest status over hype: if a project is staging, paper-mode, or not production-ready, its README says so.
