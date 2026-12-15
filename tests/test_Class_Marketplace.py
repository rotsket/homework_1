from typing import Union

import pytest
from pandas.core.indexes import category

from src.Class_Marketplace import Product, Category, Smartphone
from src.external_api import financier_operation

@pytest.fixture(autouse=True)
def apple():
    return "apple", "it's very good apple", 100, 10

@pytest.fixture(autouse=True)
def banana():
    return "banana", "it's very good banana", 100, 10

@pytest.fixture(autouse=True)
def category_fruits():
    return "fruits", "Здесь находятся товары которые фрукты", None


class NotAProduct:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

def test_Product(apple, banana):
    product1 = Product(*apple)
    product2 = Product(*banana)

    assert product1.name == "apple"
    assert product2.name == "banana"

    assert product1.description == "it's very good apple"
    assert product2.description == "it's very good banana"

    assert product1.price == 100
    assert product2.price == 100

    assert product1.quantity == 10
    assert product2.quantity == 10

    assert product1 + product2 == 2000 # __add__
    assert str(product1) == 'apple, 100руб . Остаток: 10шт' #__str__

def test_Category(category_fruits, apple):
    category = Category(*category_fruits)

    assert category.name == "fruits"
    assert category.description == "Здесь находятся товары которые фрукты"
    assert category.products == []

    assert category.categories_count == 1
    assert category.product_count == 0


    assert str(category) == 'fruits, количество продуктов: 0 шт.'

    with pytest.raises(TypeError):
        invalid_class = NotAProduct("не товар", 100, 10)
        category.add_product("не товар")
        category.add_product(invalid_class)

def Test_Product_subclass():
    smartphone1 = Smartphone("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5, 95.5,
                             "S23 Ultra", 256, "Серый")

    assert smartphone1.name == "Samsung Galaxy S23 Ultra"
    assert smartphone1.description == "Samsung Galaxy S23 Ultra"
    assert smartphone1.price == 100
    assert smartphone1.quantity == 10
    assert smartphone1.efficiency == 95.5
    assert smartphone1.model == "S23 Ultra"
    assert smartphone1.memory == 256
    assert smartphone1.color == "Серый"


# def test_Category_in_json_file(test_json_file_products):
#     file = financier_operation(test_json_file_products)
#     category = Category(*file)
#     assert category.name == "Смартфоны"
#     assert category.description == "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни"





