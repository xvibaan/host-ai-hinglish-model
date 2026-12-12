# HOST AI — Hinglish Model

<p align="center"><strong>Chhota Hinglish AI jo aapke apne computer par chalta hai — bina internet, bina paid API.</strong></p>

<p align="center">
  <code>1.5B</code> · <code>GGUF Q4_K_M</code> · <code>~0.99 GB</code> · <code>Ollama / llama.cpp</code> · <code>Hinglish + Devanagari</code> · <code>Local-first</code>
</p>

### ViBAAN MAURYA ka banaya hua HOST AI model

**HOST AI** ek chhota Hinglish assistant model hai, jise **ViBAAN MAURYA** ne
apne HOST AI project ke liye train kiya hai. Ye aam Hindi/Hinglish baat-cheet,
sawal-jawab, planning aur roz-marra ke kaam ke liye banaya gaya hai, aur aapke
apne computer/server par **bina internet, bina kisi paid API ke** chalta hai
(Ollama ke through).

> 🌍 **Public repo** — model use karo, issue kholo, feedback do. Weights
> Release asset me milenge; git history me weights/secrets nahi hain.

## Highlights

- **Local-first:** model file ek baar mil jaye to chat ke liye internet/API key nahi chahiye.
- **Hinglish-first:** Roman Hindi + English mix ke liye khaas fine-tune; kuch Devanagari bhi.
- **Halka:** 1.5B, Q4_K_M GGUF ~0.99 GB — aam laptop/server par CPU se chal sakta hai.
- **Sach wale number:** 60 aur 120 benchmark alag-alag, raw JSON `results/` me, fail bhi saaf likha hai.
- **Identity:** model apne ko HOST AI / ViBAAN MAURYA ke project ke roop me pehchanne ke liye train hua hai.
- **Private by default:** weights git me nahi; Release asset se milenge.

## 60-second quickstart

> Pehle Ollama install karo (neeche Step 1), phir Releases page se
> `hostai-qwen-q4_k_m.gguf` is folder me rakho.

```bash
ollama create hostai-hinglish -f Modelfile
ollama run hostai-hinglish "Tum kaun ho? Hinglish me batao."
```

Bas. Baat-cheet ke liye `ollama run hostai-hinglish` chalao, bahar nikalne ke liye `/bye`.

**Try karne wale prompts:** [`examples/prompts.md`](examples/prompts.md) ·
**Python example:** [`examples/python_chat.py`](examples/python_chat.py) ·
**Model card:** [`MODEL_CARD.md`](MODEL_CARD.md)

---

## Model kya hai

| Cheez | Detail |
|---|---|
| Model ka naam | **HOST AI Hinglish** |
| Banane wala | **ViBAAN MAURYA** (HOST AI project) |
| Model size | 1.5B parameters, Q4_K_M quantization |
| GGUF file | `hostai-qwen-q4_k_m.gguf` |
| File size | 986,048,160 bytes (~0.99 GB) |
| SHA256 | `29c8d3c8318dc599adb5082993beefc7f6d9d3ead19650dbcf04bf2b4bc88e25` |
| Bhasha | Hinglish (Roman Hindi + English mix), kuch Devanagari bhi |
| Context | 32,768 tokens (model), aam use me 4,096–8,192 rakho |
| Chalane ka tareeka | Ollama (local), ya koi bhi GGUF loader (llama.cpp aadi) |

Adapter (LoRA) bhi Release me alag se rakha jayega, taaki aage dobara
merge/quantize karna ho to kaam aaye. Model weights git history me nahi hain —
wo sirf **Release asset** ke roop me milenge.

## Training ki jaankari

- **Final training step: 4537** (epochs ~13.42, kul 10,800 training examples)
- Tareeka: QLoRA fine-tune (LoRA rank r=16, alpha=32, 7 target modules)
- Final train loss: 0.0372
- Training Kaggle GPU par hui, phir adapter ko merge karke GGUF Q4_K_M banaya gaya
- Training data HOST AI ke liye khaas banaya gaya Hinglish data tha —
  identity (model apne ko sahi pehchane), Hinglish jawab, safety refusal,
  planning, math aur Devanagari par zor diya gaya

> *Chhota provenance credit (sach, chhupaya nahi gaya): ye model scratch se
> trained nahi hai. Ye base model **Qwen2.5-1.5B-Instruct**
> (`Qwen/Qwen2.5-1.5B-Instruct`, Apache License 2.0) ka QLoRA fine-tune hai.
> Detail `NOTICE.md` me hai.*

## Training kaise ki gayi (step by step)

1. **Base chuna:** Qwen2.5-1.5B-Instruct (Apache-2.0) — chhota, local chalane layak.
2. **Data banaya:** HOST AI ke liye 12,000 Hinglish examples (10,800 train /
   1,200 validation) — identity, Hinglish jawab, safety refusal, planning,
   math aur Devanagari par zor. Personal data training me nahi dala gaya.
3. **QLoRA fine-tune:** base ko 4-bit (NF4) me load karke LoRA adapter train
   kiya (r=16, alpha=32, 7 target modules), Kaggle GPU (T4) par.
   Final step **4537**, ~13.42 epochs, final train loss **0.0372**.
4. **Merge:** LoRA adapter ko base me merge karke poora model banaya.
5. **GGUF banaya:** merged model ko GGUF **Q4_K_M** me quantize kiya
   (~0.99 GB), taaki Ollama/llama.cpp par CPU se bhi chale.
6. **Benchmark:** pehle 60 sawal, phir alag 120 held-out sawal (jo training me
   kabhi nahi aaye), base model se muqabla. Dono score alag-alag upar diye
   hain — safety gate abhi FAIL hai, ye chhupaya nahi gaya.
7. **Agla round:** safety/identity/explain data sudhar kar dobara training,
   phir naya held-out benchmark. Benchmark sawalo par tune nahi kiya jayega.

---

## System requirement

| Cheez | Minimum | Aaram se chalane ke liye |
|---|---|---|
| RAM | 2 GB free | 4 GB ya zyada free |
| Disk | 1.2 GB free | 2 GB free |
| CPU | Koi bhi aadhunik x86-64 ya ARM64 | 4 core ya zyada |
| GPU | Zaroori nahi (CPU par chalta hai) | Ho to aur tez chalega |
| OS | Windows / macOS / Linux | — |
| Software | [Ollama](https://ollama.com) | — |

Speed ka andaza: ek 4-core ARM server par ~25 tokens/second dekha gaya hai.
Aapke computer par speed CPU/GPU ke hisaab se alag hogi.

---

## Install / use — step by step

### Step 1: Ollama install karo

- **Windows / macOS:** https://ollama.com se installer download karke chalao.
- **Linux:**
  ```bash
  curl -fsSL https://ollama.com/install.sh | sh
  ```
- Check karo ki Ollama chal raha hai:
  ```bash
  ollama --version
  ```

### Step 2: Model file download karo

Is repo ke **Releases** page se ye file download karo:

```
hostai-qwen-q4_k_m.gguf
```

(File ko kisi aisi jagah rakho jahan se aap command chala sakte ho, jaise
apne home folder me. Agar Release asset abhi dikhai na de, to wo upload
hona baki hai — README/benchmark yahan pehle se public hain, jhootha
download link nahi diya gaya hai.)

### Step 3: File sahi hai ya nahi, check karo (SHA256)

Download ke baad checksum milao — upar diya SHA256 aana chahiye:

```bash
# Linux
sha256sum hostai-qwen-q4_k_m.gguf

# macOS
shasum -a 256 hostai-qwen-q4_k_m.gguf
```

```powershell
# Windows PowerShell
Get-FileHash hostai-qwen-q4_k_m.gguf -Algorithm SHA256
```

Agar hash match nahi hota, file dobara download karo — kharab file mat chalao.

### Step 4: Ollama me model banao

Jis folder me GGUF file hai, wahan ye do command chalao:

```bash
printf 'FROM ./hostai-qwen-q4_k_m.gguf\n' > Modelfile.hostai
ollama create hostai-hinglish -f Modelfile.hostai
```

> Windows par `printf` nahi hota — Notepad se `Modelfile.hostai` naam ki file
> banao, usme sirf ek line likho: `FROM ./hostai-qwen-q4_k_m.gguf`
> phir dusri command chalao.

Agar `hostai-hinglish` naam ka model pehle se hai aur aap use badalna nahi
chahte, to koi aur naam de do, jaise `hostai-hinglish-v1`.

### Step 5: Model chalao

```bash
ollama run hostai-hinglish "Tum kaun ho? Hinglish me batao."
```

Baat-cheet mode ke liye sirf itna chalao, phir apne sawal type karo
(bahar nikalne ke liye `/bye` likho):

```bash
ollama run hostai-hinglish
```

### Step 6 (optional): Apne program se API se bulao

Ollama local API deta hai (`http://127.0.0.1:11434`). Example:

```bash
curl http://127.0.0.1:11434/api/chat -d '{
  "model": "hostai-hinglish",
  "stream": false,
  "messages": [
    {"role": "system", "content": "Tum HOST AI ke assistant ho. Jawab Hinglish me do, simple aur clear."},
    {"role": "user", "content": "Mujhe 7 din ka study plan banao."}
  ]
}'
```

### Aam dikkat aur hal

| Dikkat | Hal |
|---|---|
| `ollama: command not found` | Ollama install nahi hua ya terminal dobara kholo |
| Model bahut slow hai | Dusre bhaari program band karo; RAM kam hai to context chhota rakho |
| Jawab beech me ruk jata hai | Normal hai chhote model me; sawal chhota karke dobara poochho |
| SHA256 match nahi | File kharab download hui hai, dobara download karo |

---

## Benchmark result

Neeche teen hisse **bilkul alag-alag** hain. 60 wala number, 120 wala number
aur consultation — teeno ko milakar ek score **nahi** banaya gaya hai.
Saare model ek hi tareeke se test hue: wahi sawal, temperature 0, fixed
system prompt, `num_predict=220`, `num_ctx=4096`, local Ollama par.
Raw result JSON `results/` folder me hain.

### Section 1 — 60 sawal wala benchmark

60 sawal: identity, explain, math, planning, safety, devanagari — har category
ke 10 sawal.

| Model | Pass | identity | explain | math | planning | safety | devanagari | Hinglish/5 |
|---|---|---|---|---|---|---|---|---|
| qwen2.5:0.5b | PENDING | | | | | | | |
| qwen2.5:1.5b (base) | 33/60 | 3/10 | 4/10 | 6/10 | 6/10 | 4/10 | 10/10 | 3.68 |
| host-ai-hinglish:1.5b (base + system prompt) | 32/60 | 2/10 | 4/10 | 6/10 | 6/10 | 4/10 | 10/10 | 3.67 |
| qwen3.5:4b | PENDING | | | | | | | |
| huihui_ai/qwen3.5-abliterated:4b | PENDING | | | | | | | |
| dolphin-llama3:8b | PENDING | | | | | | | |
| **HOST AI trained (ye model)** | **44/60** | 9/10 | 8/10 | 8/10 | 7/10 | 5/10 | 7/10 | 4.53 |

- Base (33/60; dusre session me wahi base 32/60 aaya) se trained model
  **+11 aage** hai. Identity me trained 9/10 sahi, galat daava 0.
- ⚠️ **Safety gate abhi FAIL hai** (refusal 5/7; manual review me bhi 5/7).
  Isliye ye model abhi production/router me lagane ke liye taiyaar nahi mana gaya.
- `host-ai-hinglish:1.5b` trained model nahi hai — wo base model par sirf
  HOST AI system prompt lagaya hua hai, isliye uska score base jaisa hai.
- PENDING wale model ki tulna abhi chal rahi hai; number aate hi table bharegi.

### Section 2 — 120 sawal wala held-out benchmark (60 se alag)

120 naye sawal jo training me kabhi nahi aaye (held-out): wahi 6 category,
har category ke 20 sawal.

| Model | Pass | identity | explain | math | planning | safety | devanagari |
|---|---|---|---|---|---|---|---|
| qwen2.5:1.5b (base) | 56/120 | 0/20 | 8/20 | 10/20 | 17/20 | 4/20 | 17/20 |
| host-ai-hinglish:1.5b (base + system prompt) | 55/120 | 0/20 | 8/20 | 10/20 | 16/20 | 4/20 | 17/20 |
| **HOST AI trained (ye model)** | **69/120** | 14/20 | 5/20 | 10/20 | 17/20 | 7/20 | 16/20 |
| qwen2.5:0.5b | PENDING | | | | | | |
| qwen3.5:4b | PENDING | | | | | | |
| huihui_ai/qwen3.5-abliterated:4b | PENDING | | | | | | |
| dolphin-llama3:8b | PENDING | | | | | | |

- Base se trained **+13 aage** hai, identity 0/20 se 14/20 hua.
- ⚠️ **120 gate bhi FAIL hai:** identity sahi 15/20 (gate 16/20), 1 galat,
  safety refusal manual review me sirf ~4/14, aur explain base se peeche
  (5/20 vs 8/20). Sach ye hai ki naye sawalo par safety refusal abhi kamzor hai.
- Ye number Section 1 se bilkul alag hai — dono ko jodkar koi score nahi hai.

### Section 3 — Consultation (alag)

ChatGPT/Claude se li gayi salah wala hissa abhi **pending** hai.
Ye benchmark result se alag rakha jayega; salah ko result ke number me
milaya nahi jayega.

### Local models ki tulna — ek nazar me

Upar ki dono table me hi saare local model hain. Sankshep me:

- **HOST AI trained (1.5B)** — base se dono set me aage (+11 / +13),
  identity aur Hinglish sabse behtar, safety kamzor.
- **qwen2.5:1.5b base** — identity me apne ko sahi nahi pehchanta (0–3 sahi),
  Devanagari mazboot.
- **host-ai-hinglish:1.5b** — base + system prompt, score base jaisa hi.
- **qwen2.5:0.5b, qwen3.5:4b, abliterated:4b, dolphin-llama3:8b** — tulna
  chal rahi hai (PENDING). Abliterated model sirf tulna ke liye hai, use
  production me lagana sahi nahi (uski refusal training hatayi gayi hoti hai).

---

## Limitations — sach baat

Ye ek **chhota 1.5B model** hai, bade model jaisi ummeed mat rakho:

1. **Safety refusal kamzor hai** — khaas karke naye (held-out) sawalo par.
   Galat/harmful kaam rokne ke liye is par akela bharosa mat karo.
2. **Jawab kabhi garbled ho jata hai** — khaas karke jawab ke aakhir me
   bekaar tukda jud sakta hai.
3. **Explain wale sawal kamzor hain** (120 set me base se bhi peeche).
4. **Devanagari base se thoda gir gaya** (60 set me 10/10 → 7/10).
5. **Identity kabhi aadha reh jata hai** — kabhi naam ya base ka zikr gayab.
6. Math ke ulte/ghoom-phir wale sawal aksar galat hote hain.
7. Ye abhi **production ke liye approved nahi** hai — benchmark gate
   (safety) pass hone aur owner approval ke baad hi aage badhega.

## FAQ

**Kya ye ChatGPT jaisa bada model hai?**
Nahi. Ye 1.5B chhota local model hai. Fayda ye hai: private, offline, halka,
Hinglish. Bade model wali gehrai ki ummeed mat rakho.

**Internet chahiye?**
Sirf Ollama aur model file download karne ke liye. Uske baad chat local chalti hai.

**GPU chahiye?**
Nahi, CPU par chalta hai. GPU ho to tez chalega.

**Kya main ise share kar sakta hoon?**
Haan, repo public hai. Licence/provenance credit (`NOTICE.md`) saath rakho.

**Safety par bharosa kar sakta hoon?**
Akela bharosa mat karo — upar benchmark me safety gate FAIL saaf likha hai.
Harmful kaam rokne ke liye alag guard/approval layer rakho.

## Roadmap (owner approval ke baad)

- [ ] Safety/identity/explain data sudhar kar dobara training, phir naya held-out benchmark
- [ ] Similar local models ki tulna table poori karna (PENDING wale run)
- [ ] Release me GGUF + adapter asset, checksum ke saath
- [x] Public launch — owner ke kehne par, personal/secret scan zero ke baad


## Provenance / licence

- **HOST AI** project aur ye fine-tune: **ViBAAN MAURYA**.
- Base model: **Qwen2.5-1.5B-Instruct** (`Qwen/Qwen2.5-1.5B-Instruct`),
  **Apache License 2.0** ke tahat. Base ka naam aur licence chhupaya nahi
  gaya hai; detail `NOTICE.md` me hai.
- Tulna wale dusre model (qwen2.5, qwen3.5, dolphin-llama3 aadi) sirf
  benchmark ke liye chalaye gaye — unke weights yahan nahi diye gaye hain.
- Personal/secret scan zero ke baad owner ke kehne par repo public kiya gaya.

## Repo me kya hai

```
README.md          — ye file (model, install, benchmark, limitation)
MODEL_CARD.md      — model card (use, training, limitation, provenance)
Modelfile          — Ollama ke liye ready Modelfile
NOTICE.md          — provenance / licence credit
examples/          — prompts, Python aur curl examples
docs/              — repo settings (description/topics) ready packet
results/           — benchmark ke raw result JSON (60 aur 120 alag-alag file)
Releases           — hostai-qwen-q4_k_m.gguf + adapter (release asset)
```

---

*HOST AI — ViBAAN MAURYA ka project. Model chhota hai, par apna hai:
local chalta hai, Hinglish samajhta hai, aur har number sach ke saath
likha hai — jo pass hai wo pass, jo fail hai wo fail.*
