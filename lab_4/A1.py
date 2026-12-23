import random
import time


while True:
    try:
        n = int(input("Введите количество примеров: "))
        if n > 0:
            break
        print("Введите положительное число!")
    except ValueError:
        print("Пожалуйста, введите целое число!")

correct_answers = 0
total_time = 0.0

for i in range(1, n + 1):
    print(f"Вопрос {i}/{n}")
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    
    
    start_time = time.time()
    
    while True:
        try:
            answer = int(input(f"{a} × {b} = "))
            break
        except ValueError:
            print("Пожалуйста, введите целое число!")
            
    spent_time = time.time() - start_time
    total_time += spent_time
    
    if answer == a * b:
        correct_answers += 1
        print(f"Верно! (Время: {spent_time:.1f} сек)")
    else:
        print(f"Неверно! Правильно: {a * b} (Время: {spent_time:.1f} сек)")


avg_time = total_time / n
percent = (correct_answers / n) * 100

print("=" * 40)
print("СТАТИСТИКА:")
print("=" * 40)
print(f"Общее время: {total_time:.1f} секунд")
print(f"Среднее время на вопрос: {avg_time:.1f} сек")
print(f"Правильных ответов: {correct_answers}/{n}")
print(f"Процент правильных: {percent:.1f}%")
