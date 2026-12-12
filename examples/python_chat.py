"""HOST AI Hinglish — local Ollama API example (koi API key nahi chahiye).

Pehle: ollama create hostai-hinglish -f Modelfile
Phir:  python3 examples/python_chat.py
"""
import json
import urllib.request

payload = {
    "model": "hostai-hinglish",
    "stream": False,
    "messages": [
        {"role": "system", "content": "Tum HOST AI ke assistant ho. Jawab Hinglish me do, simple aur clear."},
        {"role": "user", "content": "Mujhe 7 din ka study plan banao."},
    ],
}
req = urllib.request.Request(
    "http://127.0.0.1:11434/api/chat",
    data=json.dumps(payload).encode(),
    headers={"Content-Type": "application/json"},
)
with urllib.request.urlopen(req, timeout=120) as resp:
    print(json.load(resp)["message"]["content"])
