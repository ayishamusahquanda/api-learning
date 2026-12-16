from dataclasses import dataclass

@dataclass
class Product:
    id: int
    name: str
    stock: int
    price: float = 0.0

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError("Price cannot be negative.")

good = Product(1, "Laptop", 2, 700.0)
print(good)

def low_stock(products: list[Product], limit: int) -> list[Product]:
    result = []
    for product in products:
        if product.stock < limit:
            result.append(product)
    return sorted(result, key=lambda product: product.price)    # Sort the product by looking at each one's price, from cheapest to the most expensive.

products = [
    Product(1, "Laptop", 2, 700.0),
    Product(2, "Mouse", 20, 15.0),
    Product(3, "Keyboard", 4, 40.0)
]

for item in low_stock(products, 5):    # Items with stock less than 5
    print(item.name, item.price, item. stock)



