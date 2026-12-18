# 1. Очистка и регистр
text = "  Привет, Python!  "
text = text.strip()
print(text)
print(text.upper())
print(text.lower())

# 2. Индексы и срезы
word = "программа"
print(word[0])
print(word[-1])
print(word[:3])
print(word[::-1])

# 3. Разбиение и сборка
fio = "Иванов Иван Иванович"
parts = fio.split()
for part in parts:
    print(part)
print(" | ".join(parts))

# 4. Каталог товаров
prices = {"яблоко": 80, "груша": 120}
prices["слива"] = 150
prices["яблоко"] = 90
del prices["груша"]
print(prices)
print(len(prices))

# 5. Профиль студента
student = {"name": "Аня", "group": "ИВТ-21"}
print(student["name"])
print(student.get("age", "не указан"))
print("group" in student)

# 6. Успешные результаты
scores = {"Аня": 85, "Борис": 54, "Вера": 91}
for name, score in scores.items():
    if score >= 60:
        print(name, "—", score)

# 7. Частота слов
cities = "москва казань москва"
counts = {}
for city in cities.split():
    counts[city] = counts.get(city, 0) + 1

for city, count in counts.items():
    print(city, count)
