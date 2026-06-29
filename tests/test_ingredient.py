from praktikum.ingredient import Ingredient
from data.data_burger import name_ingredient, price_ingredient, type_ingredient


class TestIngredient:

    def test_init_sets_type_name_price(self):
        ingredient = Ingredient(type_ingredient, name_ingredient, price_ingredient)

        assert ingredient.name == name_ingredient
        assert ingredient.price == price_ingredient
        assert ingredient.type == type_ingredient

    def test_get_price(self, ingredient):

        assert ingredient.get_price() == price_ingredient

    def test_get_name(self, ingredient):
        
        assert ingredient.get_name() == name_ingredient

    def test_get_type(self, ingredient):

        assert ingredient.get_type() == type_ingredient


