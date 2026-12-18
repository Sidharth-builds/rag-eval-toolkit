with open("notes.txt", encoding="utf-8") as f:
    notes = f.read()

with open("questions.txt", encoding="utf-8") as f:
    questions_text = f.read()

pairs = []

for line in questions_text.split("\n"):
    line = line.strip()
    if line.startswith("Q"):
        question = line.split(":", 1)[1].strip()
    elif line.startswith("A"):
        answer = line.split(":", 1)[1].strip()
        pairs.append((question, answer))


def get_answer(question, notes):
    return "Electronic mail."


def is_correct(ai_answer, correct_answer):
    return correct_answer.lower() in ai_answer.lower()


score = 0

for question, correct_answer in pairs:
    ai_answer = get_answer(question, notes)
    if is_correct(ai_answer, correct_answer):
        print("PASS:", question)
        score = score + 1
    else:
        print("FAIL:", question)

print()
print("Score:", score, "out of", len(pairs))