import pytest
from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE

class TestDatabase:

    def test_available_buns(self):
        database = Database()
        assert len(database.available_buns()) == 3

    def test_available_ingredients(self):
        database = Database()
        assert len(database.available_ingredients()) == 6

    @pytest.mark.parametrize('ingredient_type, expected_count', [
        (INGREDIENT_TYPE_SAUCE, 3),
    ])
    def test_ingredients_count_by_type(self, ingredient_type, expected_count):
        database = Database()
        count = sum(
            1 for ingredient in database.available_ingredients()
            if ingredient.get_type() == ingredient_type
        )
        assert count == expected_count
