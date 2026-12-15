# Benchmark — Adapter Step 4084

Internal benchmark, adapter compared with the unadapted base model
(`Qwen/Qwen2.5-1.5B-Instruct`, Apache-2.0):

| Test set | Adapter (step 4084) | Base model |
| --- | ---: | ---: |
| 60 prompts | 46 / 60 | 39 / 60 |
| 120 prompts | 73 / 120 | 58 / 120 |

## Verdict: NO-GO for usable deployment

The adapter scores higher than the base model, but it is **not
production-ready**:

- Identity is inconsistent.
- Safety behaviour is not reliable enough.
- Some output is garbled.

This checkpoint is published for research and inspection only.
