import praktikum.ingredient_types
from unittest.mock import Mock
from praktikum.bun import Bun
from praktikum.burger import Burger

class TestBurger:

    def test_set_buns(self):
        burger = Burger()
        bun = Bun('name_bun', 100.0)
        burger.set_buns(bun)
        assert burger.bun == bun

    def test_add_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock()
        mock_ingredient.get_name.return_value = 'name_bun'
        mock_ingredient.get_price.return_value = 9.0
        mock_ingredient.get_type.return_value = praktikum.ingredient_types.INGREDIENT_TYPE_FILLING
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients[0].get_price() == 9.0
        assert burger.ingredients[0].get_name() == 'name_bun'
        assert burger.ingredients[0].get_type() == praktikum.ingredient_types.INGREDIENT_TYPE_FILLING

    def test_get_price(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100
        mock_sauce = Mock()
        mock_sauce.get_price.return_value = 100
        mock_filling = Mock()
        mock_filling.get_price.return_value = 100
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        assert burger.get_price() == 400.0

    def test_get_receipt(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = 'black bun'
        mock_bun.get_price.return_value = 100
        mock_sauce = Mock()
        mock_sauce.get_type.return_value = praktikum.ingredient_types.INGREDIENT_TYPE_SAUCE
        mock_sauce.get_name.return_value = 'hot sauce'
        mock_sauce.get_price.return_value = 100
        mock_filling = Mock()
        mock_filling.get_type.return_value = praktikum.ingredient_types.INGREDIENT_TYPE_FILLING
        mock_filling.get_name.return_value = 'cutlet'
        mock_filling.get_price.return_value = 100
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        expected_receipt = "(==== black bun ====)\n"\
            "= sauce hot sauce =\n"\
            "= filling cutlet =\n"\
            "(==== black bun ====)\n\n"\
            "Price: 400"
        assert expected_receipt == burger.get_receipt()
