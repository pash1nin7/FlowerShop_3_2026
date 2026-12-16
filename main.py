from typing import Optional


def find_product(name: str, products: list) -> Optional[dict]:
    """Ищет товар по названию и возвращает словарь или None."""
    for product in products:
        if product["name"] == name:
            return product
    return None


def total_quantity(product: dict) -> int:
    """Сумма всех количеств по размерам товара."""
    return sum(product["sizes"].values())


def total_sum(cart: list) -> float:
    """Итоговая сумма корзины: цена * количество по каждой позиции."""
    return sum(item["price"] * item["quantity"] for item in cart)

def search_products(query: str, products: list) -> list:
    """Возвращает товары, в названии которых есть подстрока query (без учёта регистра)."""
    return [p for p in products if query.lower() in p["name"].lower()]

def add_to_cart(cart: list, product: dict, size: str, quantity: int) -> None:
    """Добавляет позицию в корзину."""
    cart.append({
        "name": product["name"],
        "price": product["price"],
        "size": size,
        "quantity": quantity,
    })


def remove_from_cart(cart: list, name: str) -> None:
    """Удаляет из корзины все позиции с заданным названием."""
    cart[:] = [item for item in cart if item["name"] != name]


def change_quantity(cart: list, name: str, new_qty: int) -> None:
    """Меняет количество позиции по названию."""
    for item in cart:
        if item["name"] == name:
            item["quantity"] = new_qty


def cheapest_product(products: list) -> dict:
    return min(products, key=lambda p: p["price"])


def most_expensive_product(products: list) -> dict:
    return max(products, key=lambda p: p["price"])


def price_with_discount(product: dict) -> float:
    return round(product["price"] * (1 - product["discount"] / 100), 2)


def print_catalog(products: list) -> None:
    for p in products:
        print(f"{p['name']} — {p['price']} руб., всего: {total_quantity(p)} шт.")


def print_cart(cart: list) -> None:
    if not cart:
        print("Корзина пуста")
        return
    for item in cart:
        print(f"{item['name']} (размер {item['size']}) — {item['price']} руб. x {item['quantity']} шт.")


print("Магазин «Букет» запущен")
print("Добро пожаловать!")

goods_name = "Роза"
goods_price = 350.0
goods_is_have = True

print(goods_name)
print(goods_price)
print(goods_is_have)
print("Товар:", goods_name, "Цена:", goods_price, "Наличие:", goods_is_have)

goods_quantity = int(input("Введите количество: "))
if goods_quantity <= 3:
    print("Мало на складе")
else:
    print("Достаточно на складе")

GOODS = ["Роза", "Тюльпан", "Пион", "Хризантема", "Лилия"]
for i in range(len(GOODS)):
    print(f"{i + 1}.", GOODS[i])

goods = {
    "name": "Роза",
    "category": "Срезанные цветы",
    "price": goods_price,
    "country": "Belarus",
    "quantity": 12,
}

print(f"\nТовар: {goods['name']}, цена: {goods['price']} руб.")

# Новая цена +10% и новое поле description
goods["price"] = round(goods["price"] * 1.1, 2)
goods["description"] = "Цветик-светик"
print(f"Новая цена: {goods['price']} руб.\n")

products = [
    {
        "name": "Тюльпан",
        "category": "Срезанные цветы",
        "price": 210.0,
        "discount": 0,
        "sizes": {"6": 54, "7": 77, "10": 92},
    },
    {
        "name": "Роза",
        "category": "Срезанные цветы",
        "price": 214.0,
        "discount": 15,
        "sizes": {"12": 48, "13": 17, "14": 8},
    },
    {
        "name": "Пион",
        "category": "Срезанные цветы",
        "price": 160.0,
        "discount": 5,
        "sizes": {"12": 14, "13": 17, "14": 20},
    },
    {
        "name": "Хризантема",
        "category": "Срезанные цветы",
        "price": 194.0,
        "discount": 20,
        "sizes": {"12": 14, "13": 17, "14": 20},
    },
    {
        "name": "Лилия",
        "category": "Срезанные цветы",
        "price": 308.0,
        "discount": 0,
        "sizes": {"12": 14, "13": 17, "14": 20},
    },
    {
        "name": "Орхидея",
        "category": "Горшечные",
        "price": 450.0,
        "discount": 10,
        "sizes": {"горшок 12": 5, "горшок 15": 3},
    },
    {
        "name": "Букет «Весенний»",
        "category": "Букеты",
        "price": 550.0,
        "discount": 25,
        "sizes": {"S": 2, "M": 1},
    },
    {
        "name": "Букет «Романтика»",
        "category": "Букеты",
        "price": 700.0,
        "discount": 0,
        "sizes": {"M": 4, "L": 6},
    },
]

print("Каталог товаров:")
print_catalog(products)

print("\nПоиск товара «Пион»:", find_product("Пион", products))
print("Общее количество роз:", total_quantity(find_product("Роза", products)))

demo_cart = [
    {"name": "Роза", "price": 120.0, "quantity": 50},
    {"name": "Тюльпан", "price": 140.0, "quantity": 73},
]
print("Итоговая сумма корзины:", total_sum(demo_cart), "руб.")

products_price_asc = sorted(products, key=lambda p: p["price"])
products_name_asc = sorted(products, key=lambda p: p["name"])

print("\nПо возрастанию цены:")
for p in products_price_asc:
    print(f"{p['name']} — {p['price']}")

print("\nПо названию (алфавитный порядок):")
for p in products_name_asc:
    print(f"{p['name']} — {p['price']}")

filtered_quantity = [p for p in products if total_quantity(p) <= 3]
filtered_price = [p for p in products if p["price"] < 200]
filtered_category = [p for p in products if p["category"] == "Букеты"]

print("\nТовары с общим количеством <= 3:")
print_catalog(filtered_quantity)

print("\nТовары дешевле 200 рублей:")
print_catalog(filtered_price)

print("\nТовары категории «Букеты»:")
print_catalog(filtered_category)

for query in ("ро", "ли", "букет"):
    print(f"\nПоиск по запросу «{query}»:")
    results = search_products(query, products)
    if results:
        print_catalog(results)
    else:
        print("Ничего не найдено")

cart = []
add_to_cart(cart, find_product("Роза", products), "12", 5)
add_to_cart(cart, find_product("Пион", products), "13", 3)
add_to_cart(cart, find_product("Тюльпан", products), "7", 10)

print("\nКорзина:")
print_cart(cart)
print(f"Итого: {total_sum(cart)} руб.")

# Меняем количество одной позиции и удаляем другую
change_quantity(cart, "Роза", 7)
remove_from_cart(cart, "Тюльпан")

print("\nКорзина после изменений:")
print_cart(cart)
print(f"Итого: {total_sum(cart)} руб.")

while True:
    print("\nМеню:")
    print("1 — Показать каталог")
    print("2 — Добавить товар в корзину")
    print("3 — Показать корзину")
    print("0 — Выход")
    choice = input("Выберите пункт меню: ")

    if choice == "1":
        print_catalog(products)
    elif choice == "2":
        name = input("Название товара: ")
        product = find_product(name, products)
        if product is None:
            print("Товар не найден")
        else:
            size = input("Размер: ")
            quantity = int(input("Количество: "))
            add_to_cart(cart, product, size, quantity)
            print("Товар добавлен в корзину")
    elif choice == "3":
        print_cart(cart)
        print(f"Итого: {total_sum(cart)} руб.")
    elif choice == "0":
        break
    else:
        print("Неизвестный пункт меню, попробуйте ещё раз")

orders = [
    {
        "date": "2024-03-05",
        "client": "Иванов",
        "items": [
            {"name": "Роза", "price": 214.0, "quantity": 5},
            {"name": "Пион", "price": 160.0, "quantity": 3},
        ],
    },
    {
        "date": "2024-03-01",
        "client": "Петрова",
        "items": [
            {"name": "Букет «Романтика»", "price": 700.0, "quantity": 1},
        ],
    },
    {
        "date": "2024-03-03",
        "client": "Сидоров",
        "items": [
            {"name": "Тюльпан", "price": 210.0, "quantity": 10},
            {"name": "Хризантема", "price": 194.0, "quantity": 7},
        ],
    },
]

orders.sort(key=lambda o: o["date"])
print("\nЗаказы (отсортированы по дате):")
for order in orders:
    print(f"{order['date']} — {order['client']}: итого {total_sum(order['items'])} руб.")

cheap = cheapest_product(products)
expensive = most_expensive_product(products)
print(f"\nСамый дешёвый товар: {cheap['name']} — {cheap['price']} руб.")
print(f"Самый дорогой товар: {expensive['name']} — {expensive['price']} руб.")

print("\nТовары со скидкой больше 10%:")
for p in products:
    if p["discount"] > 10:
        print(f"{p['name']} — цена со скидкой: {price_with_discount(p)} руб. (скидка {p['discount']}%)")

average_quantity = sum(total_quantity(p) for p in products) / len(products)
print(f"\nСреднее количество по всем товарам: {average_quantity:.1f} шт.")
print("Товары с количеством выше среднего:")
for p in products:
    if total_quantity(p) > average_quantity:
        print(f"{p['name']} — {total_quantity(p)} шт.")
