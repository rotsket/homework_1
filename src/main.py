import time
from pprint import pprint

import src
from src.Class_Marketplace import Product, Category, Smartphone, LawnGrass
from src.generators import transaction_descriptions
from src.processing import filter_by_state, sort_by_date
from src.external_api import financier_operation, find_object, counter_operations, transaction_to_currency

support_formates = ["EXECUTED", "CANCELED", "PENDING"]

error_status = False

if __name__ == '__main__':
    smartphone1 = Smartphone("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5, 95.5,
                         "S23 Ultra", 256, "Серый")
    smartphone2 = Smartphone("Iphone 15", "512GB, Gray space", 210000.0, 8, 98.2, "15", 512, "Gray space")
    smartphone3 = Smartphone("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14, 90.3, "Note 11", 1024, "Синий")

    print(smartphone1.name)
    print(smartphone1.description)
    print(smartphone1.price)
    print(smartphone1.quantity)
    print(smartphone1.efficiency)
    print(smartphone1.model)
    print(smartphone1.memory)
    print(smartphone1.color)

    print(smartphone2.name)
    print(smartphone2.description)
    print(smartphone2.price)
    print(smartphone2.quantity)
    print(smartphone2.efficiency)
    print(smartphone2.model)
    print(smartphone2.memory)
    print(smartphone2.color)

    print(smartphone3.name)
    print(smartphone3.description)
    print(smartphone3.price)
    print(smartphone3.quantity)
    print(smartphone3.efficiency)
    print(smartphone3.model)
    print(smartphone3.memory)
    print(smartphone3.color)

    grass1 = LawnGrass("Газонная трава", "Элитная трава для газона", 500.0, 20, "Россия", "7 дней", "Зеленый")
    grass2 = LawnGrass("Газонная трава 2", "Выносливая трава", 450.0, 15, "США", "5 дней", "Темно-зеленый")

    print(grass1.name)
    print(grass1.description)
    print(grass1.price)
    print(grass1.quantity)
    print(grass1.country)
    print(grass1.germination_period)
    print(grass1.color)

    print(grass2.name)
    print(grass2.description)
    print(grass2.price)
    print(grass2.quantity)
    print(grass2.country)
    print(grass2.germination_period)
    print(grass2.color)

    smartphone_sum = smartphone1 + smartphone2
    print(smartphone_sum)

    grass_sum = grass1 + grass2
    print(grass_sum)

    try:
        invalid_sum = smartphone1 + grass1
    except TypeError:
        print("Возникла ошибка TypeError при попытке сложения")
    else:
        print("Не возникла ошибка TypeError при попытке сложения")

    category_smartphones = Category("Смартфоны", "Высокотехнологичные смартфоны", [smartphone1, smartphone2])
    category_grass = Category("Газонная трава", "Различные виды газонной травы", [grass1, grass2])

    category_smartphones.add_product(smartphone3)

    print(category_smartphones.products)

    print(Category.product_count)

    try:
        category_smartphones.add_product("Not a product")
    except TypeError:
        print("Возникла ошибка TypeError при добавлении не продукта")
    else:
        print("Не возникла ошибка TypeError при добавлении не продукта")

def main():
    # --------------------------------------------------------------

    mods = (input('''Привет! Добро пожаловать в программу работы 
с банковскими транзакциями. 
Выберите необходимый пункт меню:
1. Получить информацию о транзакциях из JSON-файла
2. Получить информацию о транзакциях из CSV-файла
3. Получить информацию о транзакциях из XLSX-файла'''))
    path = ""
    print(mods)
    if "1" in mods:
        path = "../data/operations.json"
    elif "2" in mods:
        path = "../data/transactions.csv"
    elif "3" in mods:
        path = "../data/transactions_excel.xlsx"

    src.external_api.path = path

    file = financier_operation() # [*]
    # print(file) # sdfg

    # --------------------------------------------------------------

    while True:
        filtered_formats = input(str(f'''Введите статус, по которому необходимо выполнить фильтрацию. 
    Доступные для фильтровки статусы: {", ".join(support_formates)}''')).upper()

        if filtered_formats in support_formates:
            print(filtered_formats) # sdf
            file = filter_by_state(file, filtered_formats)  # [*]
            break
        else:
            print(f"Статус {filtered_formats} не поддерживается, повторите ввод\n")

    if not file and error_status:
        raise ValueError(f"Пустой список: {file}")

    print(f"Программа: Операции отфильтрованы по статусу {filtered_formats}")

    # --------------------------------------------------------------

    data_status = input("Отсортировать операции по дате? Да/Нет")
    if data_status.lower() == "да":
        data_status = True
    else:
        data_status = False

    reverse = input("Отсортировать по возрастанию или по убыванию?")
    if reverse.lower() == "убыванию":
        reverse = True
    elif reverse.lower() == "возрастанию":
        reverse = False
    else:
        reverse = None

    currency = input("Выводить только рублевые транзакции? Да/Нет")
    if currency.lower() == "да":
        currency = True
    else:
        currency = False

    find = input('''Отфильтровать список транзакций по определенному слову 
в описании? Да/Нет''')
    if find.lower() == "да":
        find = input(str("Ведите слово"))
    else:
        find = False

    print("Распечатываю итоговый список транзакций...")

    # --------------------------------------------------------------

    if data_status:
        if not reverse:
            file = sort_by_date(file)
        else:
            file = sort_by_date(file, reverse=reverse)
    if currency:
        file = transaction_to_currency(file)
    if find:
        file = find_object(file, find, mode="values")

    # --------------------------------------------------------------

    print (file)
    if file:
        print("Распечатываю итоговый список транзакций...")
        counter = counter_operations(file, "id", mode=True)
        time.sleep(1)
        print(f"Всего банковских операций по выборке: {len(counter)}")
        for transaction in file:
            pprint(transaction, indent=4)
            print("-" * 75)
    else:
        print('''Программа: Не найдено ни одной транзакции, подходящей под ваши
условия фильтрации''')

