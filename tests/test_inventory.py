import pytest

from src.inventory import (
    Inventory,
    Item,
    OutOfStockError,
    UnknownItemError,
)


@pytest.fixture
def inventory():
    inv = Inventory()
    inv.add(Item("apple", 10.0), quantity=10)
    return inv


def test_remove_unknown_item_raises(inventory):
    with pytest.raises(UnknownItemError):
        inventory.remove("banana")


@pytest.mark.parametrize(
    "percent, expected",
    [
        (0, 100.0),
        (10, 90.0),
        (100, 0.0),
    ],
)
def test_apply_discount_valid_percent(inventory, percent, expected):
    assert inventory.apply_discount(percent) == pytest.approx(expected)



def test_item_default_quantity():
    item = Item("banana", 5.0)

    assert item.quantity == 0


def test_item_accepts_zero_price():
    item = Item("free_item", 0.0)

    assert item.price == 0.0


@pytest.mark.parametrize(
    "name, price, quantity",
    [
        ("", 10.0, 0),
        ("apple", -1.0, 0),
        ("apple", 10.0, -1),
    ],
)
def test_item_rejects_invalid_values(name, price, quantity):
    with pytest.raises(ValueError):
        Item(name, price, quantity)



def test_add_new_item(inventory):
    inventory.add(Item("banana", 5.0), quantity=3)

    assert inventory.find("banana").quantity == 3


def test_add_existing_item_increases_quantity(inventory):
    inventory.add(Item("apple", 10.0), quantity=5)

    assert inventory.find("apple").quantity == 15


@pytest.mark.parametrize("quantity", [0, -1])
def test_add_rejects_invalid_quantity(inventory, quantity):
    with pytest.raises(ValueError):
        inventory.add(Item("banana", 5.0), quantity=quantity)


def test_remove_part_of_item(inventory):
    inventory.remove("apple", quantity=3)

    assert inventory.find("apple").quantity == 7


def test_remove_all_item(inventory):
    inventory.remove("apple", quantity=10)

    with pytest.raises(UnknownItemError):
        inventory.find("apple")


def test_remove_more_than_available_raises(inventory):
    with pytest.raises(OutOfStockError):
        inventory.remove("apple", quantity=11)

    assert inventory.find("apple").quantity == 10


@pytest.mark.parametrize("quantity", [0, -1])
def test_remove_rejects_invalid_quantity(inventory, quantity):
    with pytest.raises(ValueError):
        inventory.remove("apple", quantity=quantity)



def test_find_existing_item(inventory):
    item = inventory.find("apple")

    assert item.name == "apple"
    assert item.price == 10.0
    assert item.quantity == 10


def test_find_unknown_item_raises(inventory):
    with pytest.raises(UnknownItemError):
        inventory.find("banana")


def test_total_value_single_item(inventory):
    assert inventory.total_value() == pytest.approx(100.0)


def test_total_value_multiple_items(inventory):
    inventory.add(Item("banana", 5.0), quantity=4)

    assert inventory.total_value() == pytest.approx(120.0)


def test_total_value_empty_inventory():
    inv = Inventory()

    assert inv.total_value() == pytest.approx(0.0)


def test_low_stock_default_threshold(inventory):
    inventory.add(Item("banana", 5.0), quantity=2)
    inventory.add(Item("carrot", 3.0), quantity=5)

    assert inventory.low_stock() == ["banana", "carrot"]


def test_low_stock_custom_threshold(inventory):
    inventory.add(Item("banana", 5.0), quantity=2)
    inventory.add(Item("carrot", 3.0), quantity=5)

    assert inventory.low_stock(threshold=2) == ["banana"]


def test_low_stock_returns_sorted_names(inventory):
    inventory.add(Item("banana", 5.0), quantity=2)
    inventory.add(Item("carrot", 3.0), quantity=1)

    assert inventory.low_stock(threshold=5) == ["banana", "carrot"]


def test_low_stock_rejects_negative_threshold(inventory):
    with pytest.raises(ValueError):
        inventory.low_stock(threshold=-1)


@pytest.mark.parametrize("percent", [-1, 101])
def test_apply_discount_rejects_invalid_percent(inventory, percent):
    with pytest.raises(ValueError):
        inventory.apply_discount(percent)
