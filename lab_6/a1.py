import xml.etree.ElementTree as ET
from collections import Counter
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


def load_users_data():
    try:
        users_tree = ET.parse('users.xml')
        users = []
        for user_elem in users_tree.getroot().findall('user'):
            user = {
                'user_id': int(user_elem.find('user_id').text),
                'name': user_elem.find('name').text.strip(),
                'age': int(user_elem.find('age').text),
                'weight': int(user_elem.find('weight').text),
                'fitness_level': user_elem.find('fitness_level').text.strip(),
                'workouts': []
            }
            users.append(user)
        return users
    except FileNotFoundError:
        print("Файл users.xml не найден")
        return []

def load_workouts_data():
    try:
        workouts_tree = ET.parse('workouts.xml')
        workouts = []
        for w_elem in workouts_tree.getroot().findall('workout'):
            workout = {
                'workout_id': int(w_elem.find('workout_id').text),
                'user_id': int(w_elem.find('user_id').text),
                'date': w_elem.find('date').text.strip(),
                'type': w_elem.find('type').text.strip(),
                'duration': int(w_elem.find('duration').text),
                'distance': float(w_elem.find('distance').text),
                'calories': int(w_elem.find('calories').text),
                'avg_heart_rate': int(w_elem.find('avg_heart_rate').text),
                'intensity': w_elem.find('intensity').text.strip()
            }
            workouts.append(workout)
        return workouts
    except FileNotFoundError:
        print("Файл workouts.xml не найден")
        return []

def get_stats(users, workouts):
    total_workouts = len(workouts)
    total_users = len(users)
    total_calories = sum(w['calories'] for w in workouts)
    total_hours = sum(w['duration'] for w in workouts) / 60
    total_distance = sum(w['distance'] for w in workouts)

    print("ОБЩАЯ СТАТИСТИКА")
    print("=" * 27)
    print(f"Всего тренировок: {total_workouts}")
    print(f"Всего пользователей: {total_users}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км\n")




def analyze_user_activity(users):
    # Сортируем пользователей по количеству тренировок (по убыванию)
    sorted_users = sorted(users, key=lambda u: len(u['workouts']), reverse=True)

    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")
    for idx, user in enumerate(sorted_users[:3], start=1):
        w_list = user['workouts']
        count = len(w_list)
        cals = sum(w['calories'] for w in w_list)
        hours = sum(w['duration'] for w in w_list) / 60

        print(f"{idx}. {user['name']} ({user['fitness_level']}):")
        print(f"  Тренировок: {count}")
        print(f"  Калорий: {cals}")
        print(f"  Время: {hours:.1f} часов\n")

def analyze_workout_types(workouts):
    total = len(workouts)
    if total == 0:
        return

    grouped = {}
    for w in workouts:
        grouped.setdefault(w['type'], []).append(w)

    print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    for w_type, items in grouped.items():
        count = len(items)
        share = (count / total) * 100
        avg_dur = round(sum(i['duration'] for i in items) / count)
        avg_cal = round(sum(i['calories'] for i in items) / count)

        print(f"  {w_type.capitalize()}: {count} тренировок ({share:.1f}%)")
        print(f"    Средняя длительность: {avg_dur} мин")
        print(f"    Средние калории: {avg_cal} ккал")
    print()

def find_user_workouts(users, user_name):
    user = next((u for u in users if u['name'].lower() == user_name.lower()), None)
    if user:
        return user['workouts']
    return []

def analyze_user(user, workouts):
    if not user:
        print("Пользователь не найден.\n")
        return

    user_workouts = [w for w in workouts if w['user_id'] == user['user_id']]
    count = len(user_workouts)
    total_cal = sum(w['calories'] for w in user_workouts)
    total_hours = sum(w['duration'] for w in user_workouts) / 60
    total_dist = sum(w['distance'] for w in user_workouts)
    avg_cal = round(total_cal / count) if count > 0 else 0

    if count > 0:
        fav_type = Counter(w['type'] for w in user_workouts).most_common(1)[0][0]
    else:
        fav_type = "нет данных"

    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print("=" * 45)
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {count}")
    print(f"Сожжено калорий: {total_cal}")
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_dist:.1f} км")
    print(f"Средние калории за тренировку: {avg_cal}")
    print(f"Любимый тип тренировки: {fav_type}\n")



def visualize_data(users, workouts):
    # 1. Круговая диаграмма типов тренировок
    type_counts = Counter(w['type'] for w in workouts)
    plt.figure(figsize=(8, 6))
    plt.pie(
        type_counts.values(),
        labels=type_counts.keys(),
        autopct='%1.1f%%',
        startangle=90
    )
    plt.title("Распределение типов тренировок", fontweight='bold')
    plt.tight_layout()
    plt.show()

    # 2. Столбчатая диаграмма активности пользователей (количество тренировок)
    users_by_workouts = sorted(users, key=lambda u: len(u['workouts']), reverse=True)
    names_act = [u['name'] for u in users_by_workouts]
    counts_act = [len(u['workouts']) for u in users_by_workouts]

    plt.figure(figsize=(10, 5))
    bars1 = plt.bar(names_act, counts_act, color='#a6d8e7')
    plt.title("Активность пользователей (количество тренировок)", fontweight='bold')
    plt.xlabel("Пользователи")
    plt.ylabel("Количество тренировок")
    plt.xticks(rotation=45, ha='right')
    plt.ylim(0, max(counts_act) + 1)
    for bar in bars1:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.15, f"{yval}", ha='center', va='bottom', fontsize=9)
    plt.tight_layout()
    plt.show()

    # 3. Столбчатая диаграмма эффективности тренировок (калории / минуту)
    type_stats = {}
    for w in workouts:
        t = w['type']
        type_stats.setdefault(t, {'cal': 0, 'dur': 0})
        type_stats[t]['cal'] += w['calories']
        type_stats[t]['dur'] += w['duration']

    efficiency = {
        t: data['cal'] / data['dur']
        for t, data in type_stats.items() if data['dur'] > 0
    }
    sorted_eff = sorted(efficiency.items(), key=lambda x: x[1], reverse=True)
    eff_labels = [x[0] for x in sorted_eff]
    eff_values = [x[1] for x in sorted_eff]

    plt.figure(figsize=(9, 5))
    bars2 = plt.bar(eff_labels, eff_values, color='#9b4dca', width=0.6)
    plt.title("Эффективность тренировок (калории/минуту)", fontweight='bold')
    plt.xlabel("Тип тренировки")
    plt.ylabel("Калории в минуту")
    plt.xticks(rotation=45, ha='right')
    plt.ylim(0, max(eff_values) + 1)
    for bar in bars2:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.15, f"{yval:.2f}", ha='center', va='bottom', fontsize=9)
    plt.tight_layout()
    plt.show()

    # 4. Сравнительная диаграмма пользователей по общим затраченным калориям
    users_by_cal = sorted(
        users,
        key=lambda u: sum(w['calories'] for w in u['workouts']),
        reverse=True
    )
    names_cal = [u['name'] for u in users_by_cal]
    cals_vals = [sum(w['calories'] for w in u['workouts']) for u in users_by_cal]
    level_colors = {
        'продвинутый': '#ff4b3e',
        'средний': '#ffb43b',
        'начальный': '#4caf50'
    }
    bar_colors = [level_colors.get(u['fitness_level'].lower(), '#888888') for u in users_by_cal]

    plt.figure(figsize=(11, 5))
    bars3 = plt.bar(names_cal, cals_vals, color=bar_colors)
    plt.title("Сравнение пользователей по общим затраченным калориям", fontweight='bold')
    plt.xlabel("Пользователи")
    plt.ylabel("Общие калории")
    plt.xticks(rotation=45, ha='right')
    plt.ylim(0, max(cals_vals) + 400)

    for bar in bars3:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 50, f"{yval:,}", ha='center', va='bottom', fontsize=8)

    legend_handles = [
        Patch(color='#ff4b3e', label='Продвинутый'),
        Patch(color='#ffb43b', label='Средний'),
        Patch(color='#4caf50', label='Начальный')
    ]
    plt.legend(handles=legend_handles)
    plt.tight_layout()
    plt.show()




def main():
    users = load_users_data()
    workouts = load_workouts_data()

    # Привязываем тренировки к соответствующим пользователям по user_id
    for user in users:
        user['workouts'] = [w for w in workouts if w['user_id'] == user['user_id']]

    # Задача 1
    get_stats(users, workouts)

    # Задача 2
    analyze_user_activity(users)
    analyze_workout_types(workouts)

    target_user = next((u for u in users if u['name'].lower() == "борис"), None)
    analyze_user(target_user, workouts)

    # Задача 3
    visualize_data(users, workouts)

if __name__ == "__main__":
    main()
