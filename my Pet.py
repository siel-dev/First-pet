# === МІЙ ФІНАНСОВИЙ ТРЕКЕР ===
# 1. Додати витрату
# 2. Показати всі витрати
# 3. Статистика по категоріях
# 4. Перевірити місячний ліміт
# 5. Очистка всіх даних.
# 0. Вихід
# Обери дію: _

import json
FILE_NAME = "data.json"     #Я хз чуть як із цим працювати і як воно работає
DEFAULT_CATEGORIES = ["Продукти", "Розваги", "Кафе", "Транспорт", "Кіно", "Аптека"]

categories = DEFAULT_CATEGORIES.copy()  # створюємо окрему незалежну копію списку
expenses = []
monthly_limit = 1000

def save_data():        #Я хз чуть як із цим працювати і як воно работає
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        data = {"categories": categories, "expenses": expenses}
        json.dump(data, file, ensure_ascii=False, indent=4) #dump для запису

def clear_data():
    priyomka = input("Ти впевнений, що хочеш видалити ВСІ витрати та повернути стандартні категорії? (так/ні):").strip().lower()
    if priyomka in ("так", "та", "т", "да", "yes", "y", "ага", "+", "t", "true", "ta", "da", "1"):
        expenses.clear()
        categories.clear()
        categories.extend(DEFAULT_CATEGORIES)
        save_data()  # обов'язково перезаписуємо файл data.json на диску!
        print("Усі дані очищено!")
    else:
        print("Операцію скасовано.")
        return

def load_data():    #Я хз чуть як із цим працювати і як воно работає
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file) #load для читання
            # Для витрат
            expenses.clear()
            expenses.extend(data["expenses"])

            #Для категорій
            categories.clear()
            categories.extend(data["categories"])
    except FileNotFoundError:
        pass

def add_expenses():
    print (f"Наявні Категорії:",",".join(categories))

    category = " ".join(input("Обери номер або введи назву категорії: ").split())
    category = category.capitalize()
    if not category:
        print("Назва категорії не може бути порожньою.")
        return

    if category.isdigit():
        i = int(category) - 1
        if 0 <= i < len(categories):
            category = categories[i]
        else:
            print("Категорії з таким номером не існує.")
            return
    else:
        if category not in categories:
            answer = input(f"Категорії {category} не знайдено, Добавити її? Так чи Ні").lower().strip()
            if answer in ("так", "та", "т", "да", "yes", "y", "ага", "+", "t", "true", "ta", "da", "1"):
                categories.append(category)
                print(f"Категорію {category}, додано")
            else:
                print("Операцію скасовано.")
                return

    while True:
        amount_r = input("введіть суму").replace(",", ".")
        try:
            amount = float(amount_r)
            amount = round(amount, 2)
            amount = abs(amount)
            if amount == 0:
                print("Введи не 0!")
                continue
            break
        except ValueError:
            print("Введи число, а не текст!")

    comment = input("Введи свій коментарій| :) || (або Enter, щоб пропустити)").strip()

    purchase = {"Категорія":category, "Сума":amount, "Комент":comment}
    expenses.append(purchase)
    print("Витрату збережено!")

    # Викликаємо перевірку ліміту прямо всередині add_expenses:
    check_limit()
    #Збереження даних у json file через виклик функції
    save_data()

def show_expenses():
    if not expenses:
        print("Список порожній")
        return

    print("--- УСІ ВИТРАТИ ---")
    amount = 0
    for i, expense in enumerate(expenses, start=1):
        if expense["Комент"]:
            print(f" {i}. {expense['Категорія']}: {expense['Сума']}грн,Коментар: {expense['Комент']}")
        else:
            print(f" {i}. {expense['Категорія']}: {expense['Сума']}грн")

        amount += expense['Сума']
    print(f"Загальна сума покупок:{round(amount, 2)}грн")

def show_stats():
    if not expenses:
        print("Список порожній")
        return

    groups = {}
    for expense in expenses:
        category = expense['Категорія']
        amount = expense['Сума']
        groups[category] = groups.get(category, 0) + amount

    sorted_groups = sorted(groups.items(), key=lambda item:item[1], reverse=True)
    for category, amount in sorted_groups:
        print(f"{category}: {amount:.2f}грн")

def check_limit():
    amount = 0
    for expense in expenses:
        amount += expense['Сума']

    percent = round((amount/monthly_limit)*100, 1)
    ostacha = monthly_limit - amount
    if amount > monthly_limit:
        print(f"Сума боргу: {abs(ostacha):.2f}грн")
    elif percent >= 80:
        print(f"Слід економити поточна остача: {ostacha:.2f}грн, процент від ліміту :{percent:.1f}%/100%")
    else:
        print(f"Поточна остача: {ostacha:.2f}грн, процент від ліміту :{percent:.1f}%/100%")

load_data() #Для підтягування даних перед початком роботи проги
while True:
    print("Пункти меню:\n1.Додати витрату\n2.Показати всі витрати\n3.Статистика по категоріях\n4.Перевірити місячний ліміт\n5.Почистити витрати\n0.Вихід")
    value = input("_______________________________\nОбери дію:\n")
    if value == '1':
        add_expenses()
    elif value == '2':
        show_expenses()
    elif value == '3':
        show_stats()
    elif value == '4':
        check_limit()
    elif value == '5':
        clear_data()
        save_data()
    elif value == '0':
        print("Прощавай")
        break
    else:
        print("Невірний вибір, спробуй ще раз")
    print("_______________________________")
