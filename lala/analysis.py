
import pandas as pd
import matplotlib.pyplot as plt

# Создание базы данных продаж
data = {
    "id": [1, 2, 3, 4, 5, 6, 7, 8],
    "product": [
        "Ноутбук", "Телефон", "Мышь", "Клавиатура",
        "Монитор", "Телефон", "Ноутбук", "Мышь"
    ],
    "category": [
        "Техника", "Техника", "Аксессуары", "Аксессуары",
        "Техника", "Техника", "Техника", "Аксессуары"
    ],
    "price": [250000, 150000, 5000, 12000,
              85000, 150000, 250000, 5000],
    "quantity": [2, 3, 5, 2, 1, 2, 1, 4],
    "sale_date": [
        "2026-11-20", "2026-11-20",
        "2026-11-21", "2026-11-21",
        "2026-11-22", "2026-11-22",
        "2026-11-23", "2026-11-23"
    ]
}

df = pd.DataFrame(data)

# Расчёт выручки
df["revenue"] = df["price"] * df["quantity"]

print("=== ПРОВЕРКА ДАННЫХ ===")

# Задание 1. Проверка пропусков
print("\nПропуски:")
print(df.isna().sum())

# Задание 2. Поиск дубликатов
columns = ["product", "category", "price",
           "quantity", "sale_date"]

print("\nПовторяющиеся записи:")
print(df.duplicated(subset=columns).sum())

# Задание 3. Средняя цена и медиана
print("\nСредняя цена:", df["price"].mean())
print("Медиана:", df["price"].median())

# Максимальная и минимальная цена
print("Максимальная цена:", df["price"].max())
print("Минимальная цена:", df["price"].min())

# Задание 4. Анализ выбросов
print("\n=== АНАЛИЗ ВЫБРОСОВ ===")

price_before = df["price"].mean()

df.loc[len(df)] = [
    9, "Тестовый товар", "Техника",
    15000000, 1, "2026-11-23", 15000000
]

price_after = df["price"].mean()

print("Средняя цена до:", price_before)
print("Средняя цена после:", price_after)
print("Медиана после:", df["price"].median())

# Удаляем тестовую запись
df = df[df["id"] != 9]

# Задание 5. Анализ продаж по датам
df["sale_date"] = pd.to_datetime(df["sale_date"])

daily = df.groupby("sale_date")["revenue"].sum()

print("\n=== ВЫРУЧКА ПО ДНЯМ ===")
print(daily)

# Задание 6. Максимальная выручка
print("\nМаксимальная выручка:")
print(daily.idxmax(), daily.max())

# Задание 7. Минимальная выручка
print("\nМинимальная выручка:")
print(daily.idxmin(), daily.min())

# График выручки
daily.plot(kind="line", marker="o")

plt.title("Динамика продаж")
plt.xlabel("Дата")
plt.ylabel("Выручка, тенге")
plt.grid()
plt.tight_layout()
plt.show()

# Задание 8. Количество проданных товаров
daily_quantity = df.groupby("sale_date")["quantity"].sum()

daily_quantity.plot(kind="bar")

plt.title("Количество проданных товаров по дням")
plt.xlabel("Дата")
plt.ylabel("Количество товаров")
plt.tight_layout()
plt.show()

# Задание 9. Аналитические выводы
print("\n=== АНАЛИТИЧЕСКИЕ ВЫВОДЫ ===")
print("1. В базе данных содержится 8 продаж.")
print("2. Пропущенные значения отсутствуют.")
print("3. Повторяющихся продаж без учёта ID нет.")
print("4. Средняя цена отличается от медианы.")
print("5. Большая цена увеличивает среднее значение.")
print("6. Выручка меняется в зависимости от даты.")
print("7. Количество проданных товаров меняется по дням.")
