def shorten_text(text):
    while '(' in text and ')' in text:
        left = text.rfind('(')
        right = text.find(')', left)
        if right == -1:
            break
        # Если перед скобкой есть пробел, удаляем его вместе со скобками
        if left > 0 and text[left - 1] == ' ':
            left -= 1
        text = text.replace(text[left:right + 1], '', 1)
    return text.strip()

src_text = input("Исходный текст: ")
print("Укороченный текст:", shorten_text(src_text))

