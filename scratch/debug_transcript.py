import json
import os

logs_dir = r"C:\Users\lucas.costa\.gemini\antigravity\brain\87698d87-6af3-451a-b9eb-682d54819261\.system_generated\logs"
transcript_path = os.path.join(logs_dir, "transcript.jsonl")

print("Pesquisando termos no transcript.jsonl...")

with open(transcript_path, "r", encoding="utf-8") as f:
    for idx, line in enumerate(f):
        try:
            data = json.loads(line)
            source = data.get("source", "")
            type_val = data.get("type", "")
            content = data.get("content", "")
            # Print basic metadata of each step
            print(f"Linha {idx + 1}: source={source}, type={type_val}, content_length={len(content) if content else 0}")
            
            # Print snippet if it looks like the user request containing JSON
            if content and ("be" in content or "aborto" in content or "insultos" in content):
                print(f"  -> Contém palavra chave! Começo: {repr(content[:100])}")
        except Exception as e:
            print(f"  -> Erro ao parsear linha {idx + 1}: {e}")
