import time
from catalogue import Product, Catalogue

def test_20000_records():
    cat = Catalogue()
    start = time.time()
    for i in range(20000):
        cat.add_product(Product(i, f"Product {i}", 100 + (i % 500), "Electronics", i % 100))
    add_time = time.time() - start

    start = time.time()
    results = cat.search("Product 19999")
    search_time = time.time() - start

    start = time.time()
    total = cat.total_value()
    total_time = time.time() - start

    print(f"\nAdd 20k: {add_time:.2f}s | Search: {search_time:.4f}s | Total Value: {total_time:.4f}s | Count: {cat.count()}")
    assert cat.count() == 20000
    assert len(results) == 1
    assert total > 0
    # Note timing in report: Add ~0.3-0.8s on normal laptop
