import pytest
from product import Product


@pytest.fixture
def test_product():
    return Product("test", 100, 5)


def test_product_create(test_product):
    assert test_product.name == 'test'
    assert test_product.price == 100
    assert test_product.qty == 5

def test_apply_discount(test_product):
    test_product.apply_discount(10)
    assert test_product.price == 90

def test_update_desc(test_product):
    test_product.update_description("this the test product")
    assert test_product.description == 'this the test product'

@pytest.mark.parametrize(
    # nama variable
        "amount",
        [
            -1,
            "hello",
            15
        ] 
)

def test_invalid_decrease_qty(test_product, amount):
    with pytest.raises(ValueError):
        test_product.decrease_qty(amount)

def test_increase_product(test_product):
    test_product.increase_qty(3)

    assert test_product.qty == 8