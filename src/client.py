import os
import requests

BASE = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODEL = os.getenv("OLLAMA_MODEL", "qwen3:1.7b")


def post(path, payload):
    r = requests.post(BASE + path, json=payload, timeout=(5, 180))
    r.raise_for_status()
    return r.json()


def chat(messages, **extra):
    return post("/api/chat", dict(
        model=MODEL, messages=messages,
        stream=False, think=False,
        options={"num_predict": 120, "num_ctx": 2048, "temperature": 0},
        **extra,
    ))["message"]


def ask(question, system=None):
    messages = []
    if system is not None:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": question})
    return chat(messages)["content"]
