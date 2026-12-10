from client import ask

# Одинаковые вопросы и формат; меняется только персона.
questions = [
    ("Сколько будет 17 * 6?", "102"),
    ("Сколько бит в одном байте?", "8"),
    ("Сколько секунд в двух минутах?", "120"),
]

for persona in [None, "Ты эксперт по математике с 30-летним стажем."]:
    correct = 0
    for q, expected in questions:
        answer = ask(q + " Ответь только числом.", persona).strip()
        correct += int(answer == expected)
        print(persona, q, repr(answer), expected)
    print("Exact match:", correct, "/", len(questions))
# Это демонстрация методики, не статистически значимое исследование.
