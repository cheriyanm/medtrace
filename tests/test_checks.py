from medtrace.checks import is_valid_quantity


def test_normal_quantity_is_accepted():
    assert is_valid_quantity(2)


def test_impossible_quantities_are_rejected():
    assert not is_valid_quantity(0)
    assert not is_valid_quantity(-5)
    assert not is_valid_quantity(9999)


def test_deliberately_wrong():
    assert is_valid_quantity(9999)
