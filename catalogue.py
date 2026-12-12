# catalogue.py - E-commerce Product Catalogue
import re

class CatalogueError(Exception):
    pass

class Product:
    def __init__(self, product_id, name, price, category, stock):
        if not isinstance(product_id, (int, str)) or str(product_id).strip() == "":
            raise CatalogueError("Invalid product_id")
        if not isinstance(name, str) or not name.strip():
            raise CatalogueError("Name cannot be empty")
        if not isinstance(price, (int, float)) or price < 0:
            raise CatalogueError("Price must be >= 0")
        if not isinstance(category, str) or not category.strip():
            raise CatalogueError("Category cannot be empty")
        if not isinstance(stock, int) or stock < 0:
            raise CatalogueError("Stock must be >= 0 int")
        self.id = str(product_id)
        self.name = name.strip()
        self.price = float(price)
        self.category = category.strip()
        self.stock = stock

    def to_dict(self):
        return {"id": self.id, "name": self.name, "price": self.price,
                "category": self.category, "stock": self.stock}

class Catalogue:
    def __init__(self):
        self.products = {}

    def add_product(self, product):
        if not isinstance(product, Product):
            raise CatalogueError("Must be Product object")
        if product.id in self.products:
            raise CatalogueError(f"Duplicate id: {product.id}")
        self.products[product.id] = product
        return True

    def get_product(self, product_id):
        if str(product_id) not in self.products:
            raise CatalogueError("Product not found")
        return self.products[str(product_id)]

    def remove_product(self, product_id):
        if str(product_id) not in self.products:
            raise CatalogueError("Product not found")
        del self.products[str(product_id)]
        return True

    def search(self, query=""):
        if not isinstance(query, str):
            raise CatalogueError("Query must be string")
        q = query.lower().strip()
        if not q:
            return list(self.products.values())
        return [p for p in self.products.values() if q in p.name.lower() or q in p.category.lower()]

    def filter_by_category(self, category):
        return [p for p in self.products.values() if p.category.lower() == category.lower()]

    def filter_by_price(self, min_price=0, max_price=float('inf')):
        if min_price < 0 or max_price < min_price:
            raise CatalogueError("Invalid price range")
        return [p for p in self.products.values() if min_price <= p.price <= max_price]

    def sort_by_price(self, ascending=True):
        return sorted(self.products.values(), key=lambda x: x.price, reverse=not ascending)

    def total_value(self):
        return round(sum(p.price * p.stock for p in self.products.values()), 2)

    def update_stock(self, product_id, new_stock):
        if not isinstance(new_stock, int) or new_stock < 0:
            raise CatalogueError("Stock must be >= 0")
        p = self.get_product(product_id)
        p.stock = new_stock
        return p

    def count(self):
        return len(self.products)
