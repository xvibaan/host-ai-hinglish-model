# HOST AI Hinglish Fine-Tune Adapter — Step 4084

A research checkpoint of a Hinglish fine-tune adapter for HOST AI.

> **Status: NOT production-ready. NO-GO for usable deployment.**
>
> This is a research checkpoint only. It has known identity, safety, and garbled-output issues. Do not use it in production, and do not rely on it for user-facing answers without further training, evaluation, and review.

## Overview

This repository contains a LoRA / PEFT adapter checkpoint (step 4084) fine-tuned for Hinglish responses. It is published for research, inspection, and continued experimentation — not as a finished or usable model.

## Base Model

- **Base model:** `Qwen/Qwen2.5-1.5B-Instruct`
- **Base model licence:** Apache-2.0

Provenance credit: this adapter was trained on top of the Qwen2.5-1.5B-Instruct base model by the Qwen team. The base model remains subject to its Apache-2.0 licence. This adapter does not replace or redistribute the base model; you must obtain the base model separately from its original source.

## Training Summary

| Item | Value |
| --- | --- |
| Checkpoint | Step 4084 |
| Training examples | 9,539 |
| Epochs | 13.66 |
| Final training loss | 0.158 |

Training loss alone does not indicate output quality. See the benchmark results and known issues below.

## Benchmark Results

Internal benchmark, adapter compared with the unadapted base model:

| Test set | Adapter (step 4084) | Base model |
| --- | ---: | ---: |
| Set A (60 prompts) | 46 / 60 | 39 / 60 |
| Set B (120 prompts) | 73 / 120 | 58 / 120 |

The adapter scores higher than the base model on these internal sets, but the absolute scores and the known issues below mean it is **not** ready for usable deployment.

## Known Issues

- **Identity issues:** the model does not consistently maintain the intended HOST AI identity.
- **Safety issues:** safety behaviour is not reliable enough for production use.
- **Garbled output:** some generations are garbled or incoherent.

Because of these issues, the current verdict is **NO-GO for usable deployment** and **NOT production-ready**.

## Usage (Research Only)

The example below is generic and shows how to load the adapter with PEFT for local research and evaluation. Replace the adapter path with your local copy of this checkpoint.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel
import torch

base_model_id = "Qwen/Qwen2.5-1.5B-Instruct"
adapter_path = "./path-to-adapter-checkpoint"  # local copy of step 4084

tokenizer = AutoTokenizer.from_pretrained(base_model_id)
base_model = AutoModelForCausalLM.from_pretrained(
    base_model_id,
    torch_dtype=torch.float16,
    device_map="auto",
)

model = PeftModel.from_pretrained(base_model, adapter_path)
model.eval()

prompt = "Your Hinglish prompt here"
inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

with torch.no_grad():
    outputs = model.generate(**inputs, max_new_tokens=256)

print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

Always evaluate outputs before any use. Do not deploy this checkpoint to users.

## Licence

- Base model `Qwen/Qwen2.5-1.5B-Instruct`: Apache-2.0 (see the base model's original licence and notices).
- This adapter checkpoint is provided as a research artifact, as-is, without warranty of any kind.

## Disclaimer

This is an experimental research checkpoint. It is not a finished product, it is not production-ready, and it must not be presented as a usable HOST AI model.
