#!/usr/bin/env bash
# HOST AI Hinglish — local Ollama API (curl)
curl -s http://127.0.0.1:11434/api/chat -d '{
  "model": "hostai-hinglish",
  "stream": false,
  "messages": [
    {"role": "system", "content": "Tum HOST AI ke assistant ho. Jawab Hinglish me do."},
    {"role": "user", "content": "Recursion kya hota hai? Example se samjhao."}
  ]
}'
echo
