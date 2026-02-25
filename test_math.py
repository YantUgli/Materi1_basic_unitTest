from math_ops import add, minus

def test_add():
    assert add(5, 3) == 8
    assert add(5, 1) != 8
    assert add(5, 5) == 10

def test_minus():
    assert minus(5, 3) == 2
    assert minus(5, 1) != 8
    assert minus(5, 5) == 0