from client import chat

messages = [
    {"role": "system", "content": "Классифицируй: noise, waste, other."},
    {"role": "user", "content": "Громкая музыка"},
    {"role": "assistant", "content": "noise"},
    {"role": "user", "content": "Мусор на газоне"},
    {"role": "assistant", "content": "waste"},
    {"role": "user", "content": "Ночью слышен мотор"},
]

print(chat(messages)["content"])
