from praktikum.bun import Bun
from data.data_burger import name_burger, price_burger

class TestBun:
    def test_init_sets_name_and_price(self):
        bun = Bun(name_burger, price_burger)

        assert bun.name == name_burger
        assert bun.price == price_burger

    def test_get_name_returns_bun_name(self, bun):

        assert bun.get_name() == name_burger 

    def test_get_price_returns_bun_price(self, bun):

        assert bun.get_price() == price_burger
