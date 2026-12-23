"""Запускает gpt-oss-120b на Colab G4 и печатает ответ.

    uvx --from google-colab-cli colab run --gpu G4 --timeout 1800 colab/ask.py "Почему снег белый?"

Colab CLI сам арендует карту, выполнит этот файл и выключит среду.
"""
import json
import subprocess
import sys
import time
import urllib.request

URL = "http://127.0.0.1:11434"
MODEL = "gpt-oss:120b"
prompt = " ".join(sys.argv[1:]) or "Почему снег белый?"

name, mem = subprocess.check_output(
    ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"], text=True
).splitlines()[0].rsplit(",", 1)
print(f"Карта: {name}, {int(mem) / 1024:.0f} ГБ", flush=True)
if int(mem) < 80_000:
    sys.exit("Выдали не G4: памяти не хватит для gpt-oss-120b")

print("Ставлю Ollama...", flush=True)
subprocess.run(
    "set -o pipefail; apt-get -qq install -y zstd >/dev/null && curl -fsSL https://ollama.com/install.sh | sh",
    shell=True, check=True, executable="/bin/bash",
)
log = open("/tmp/ollama.log", "w")
subprocess.Popen(["ollama", "serve"], stdout=log, stderr=log)
for _ in range(60):
    try:
        urllib.request.urlopen(URL + "/api/version")
        break
    except OSError:
        time.sleep(1)
else:
    sys.exit("Ollama не запустилась:\n" + open("/tmp/ollama.log").read()[-2000:])


def post(path, body):
    req = urllib.request.Request(URL + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        for line in resp:
            msg = json.loads(line)
            if "error" in msg:
                sys.exit(msg["error"])
            yield msg


print("Скачиваю модель (около 65 ГБ)...", flush=True)
last = 0.0
for msg in post("/api/pull", {"model": MODEL}):
    if msg.get("total") and time.time() - last > 15:
        last = time.time()
        print(f"  {msg.get('completed', 0) / 1e9:.1f} / {msg['total'] / 1e9:.1f} ГБ", flush=True)

print(f"\n> {prompt}\n", flush=True)
for msg in post("/api/chat", {"model": MODEL, "messages": [{"role": "user", "content": prompt}]}):
    print(msg["message"]["content"], end="", flush=True)
print()
