import re

text = input("Введите текст: ").strip()

# Разделяем по одному или нескольким пробелам после знаков . ? !
sentences = [s.strip() for s in re.split(r'(?<=[.?!])\s+', text) if s.strip()]

for sentence in sentences:
    print(sentence)

print(f"Предложений в тексте: {len(sentences)}")

