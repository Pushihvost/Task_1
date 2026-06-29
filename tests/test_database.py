from praktikum.database import Database

class TestDatabase:

    def test_init_count_objects_after_init(self):
        database = Database()

        assert len(database.buns) == 3
        assert len(database.ingredients) == 6

    def test_available_buns_count_and_check_all_objects(self, database):

        result = database.available_buns()

        assert len(result) == 3

        assert result[0].name == "black bun"
        assert result[0].price == 100

        assert result[1].name == "white bun"
        assert result[1].price == 200

        assert result[2].name == "red bun"
        assert result[2].price == 300

    def test_available_ingredients(self, database):

     assert database.available_ingredients() is database.ingredients
