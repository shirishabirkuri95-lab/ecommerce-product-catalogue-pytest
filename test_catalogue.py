import pytest
from catalogue import Product, Catalogue, CatalogueError

@pytest.fixture
def cat():
    c = Catalogue()
    c.add_product(Product(1, "Laptop", 55000, "Electronics", 10))
    c.add_product(Product(2, "T-Shirt", 499, "Fashion", 100))
    c.add_product(Product(3, "Phone", 15000, "Electronics", 0))
    return c

# Happy Path
def test_add_and_get(cat):
    assert cat.get_product(1).name == "Laptop"
    assert cat.count() == 3

def test_search(cat):
    assert len(cat.search("laptop")) == 1
    assert len(cat.search("")) == 3
    assert len(cat.search("ELECTRONICS")) == 2

def test_filter_category(cat):
    assert len(cat.filter_by_category("Electronics")) == 2

def test_filter_price(cat):
    assert len(cat.filter_by_price(0, 1000)) == 1

def test_sort(cat):
    assert cat.sort_by_price()[0].name == "T-Shirt"
    assert cat.sort_by_price(False)[0].name == "Laptop"

def test_total_value(cat):
    assert cat.total_value() == 55000*10 + 499*100 + 0

def test_update_stock(cat):
    cat.update_stock(1, 5)
    assert cat.get_product(1).stock == 5

def test_remove(cat):
    cat.remove_product(2)
    assert cat.count() == 2

# Edge Cases
def test_empty_name():
    with pytest.raises(CatalogueError):
        Product(10, "   ", 100, "X", 1)

def test_negative_price():
    with pytest.raises(CatalogueError):
        Product(10, "A", -1, "X", 1)

def test_negative_stock():
    with pytest.raises(CatalogueError):
        Product(10, "A", 100, "X", -5)

def test_zero_price_stock_allowed():
    p = Product(10, "Free", 0, "X", 0)
    assert p.price == 0 and p.stock == 0

def test_duplicate_id(cat):
    with pytest.raises(CatalogueError):
        cat.add_product(Product(1, "Dup", 100, "X", 1))

def test_not_found(cat):
    with pytest.raises(CatalogueError):
        cat.get_product(999)

def test_invalid_search_type(cat):
    with pytest.raises(CatalogueError):
        cat.search(123)

def test_invalid_price_range(cat):
    with pytest.raises(CatalogueError):
        cat.filter_by_price(1000, 100)

def test_add_non_product(cat):
    with pytest.raises(CatalogueError):
        cat.add_product("not a product")

def test_case_insensitive_category(cat):
    assert len(cat.filter_by_category("electronics")) == 2
