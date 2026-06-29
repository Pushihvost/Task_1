import pytest
from praktikum.ingredient import Ingredient
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.database import Database
from data.data_burger import name_burger, price_burger, name_ingredient, price_ingredient, type_ingredient, name_ingredient_2, price_ingredient_2, type_ingredient_2

@pytest.fixture
def burger():
    return Burger()

@pytest.fixture
def database():
    return Database()


@pytest.fixture
def bun():
    return Bun(name_burger, price_burger)


@pytest.fixture
def ingredient():
    return Ingredient(
        type_ingredient,
        name_ingredient,
        price_ingredient
    )


@pytest.fixture
def ingredient_2():
    return Ingredient(
        type_ingredient_2,
        name_ingredient_2,
        price_ingredient_2
    )