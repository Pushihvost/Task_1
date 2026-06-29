import pytest
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from data.data_burger import price_burger, name_ingredient, price_ingredient, type_ingredient, price_ingredient_2
from unittest.mock import Mock

class TestBurger:

    def test_init_sets_bun_and_ingredient(self):
        burger = Burger()
        assert burger.bun == None
        assert len(burger.ingredients) == 0
        
    def test_set_buns_sets_bun_to_burger(self, bun, burger):

        burger.set_buns(bun)

        assert burger.bun == bun

    def test_add_ingredient_adds_one_ingredient_to_list(self, ingredient, burger):

        burger.add_ingredient(ingredient)

        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient

    def test_remove_ingredient_delete_one_ingredient_from_list(self, ingredient, burger):

        burger.add_ingredient(ingredient)
        burger.remove_ingredient(0)

        assert len(burger.ingredients) == 0

    def test_move_ingredient_replace_second_and_first_element_in_list(self, ingredient, ingredient_2, burger):

        burger.add_ingredient(ingredient) # Bacon
        burger.add_ingredient(ingredient_2) # Cheese

        burger.move_ingredient(1,0)

        assert burger.ingredients[0] == ingredient_2

    def test_get_price_count_bun_price_x2_and_two_ingredients(self, ingredient, ingredient_2, burger, bun):

        burger.set_buns(bun)
        burger.add_ingredient(ingredient)
        burger.add_ingredient(ingredient_2)

        assert burger.get_price() == price_burger*2 + price_ingredient + price_ingredient_2

    @pytest.mark.parametrize(
    "bun_price, ingredient_price, expected_price",
    [
        (100, 50, 250),
        (200, 100.5, 500.5),
        (300, 0, 600),
    ]
)
    def test_get_price(self, bun_price, ingredient_price, expected_price, burger):
        bun = Bun("bun", bun_price)
        ingredient = Ingredient(type_ingredient, name_ingredient, ingredient_price)

        burger.set_buns(bun)
        burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price

    def test_get_receipt_contains_all_ingredients(self, bun, burger, ingredient, ingredient_2):

        burger.set_buns(bun)
        burger.add_ingredient(ingredient)
        burger.add_ingredient(ingredient_2)

        expected_receipt = (
        "(==== test_burger ====)\n"
        "= filling Bacon =\n"
        "= filling Cheese =\n"
        "(==== test_burger ====)\n\n"
        "Price: 348"
    )

        assert burger.get_receipt() == expected_receipt

    def test_get_receipt_with_mock(self):
        bun = Mock()
        bun.get_name.return_value = "Black Bun"

        ingredient = Mock()
        ingredient.get_type.return_value = "SAUCE"
        ingredient.get_name.return_value = "Ketchup"

        burger = Burger()
        burger.bun = bun
        burger.ingredients = [ingredient]

        burger.get_price = Mock(return_value=210)

        receipt = burger.get_receipt()

        assert "Black Bun" in receipt
        assert "sauce Ketchup" in receipt
        assert "Price: 210" in receipt
        






