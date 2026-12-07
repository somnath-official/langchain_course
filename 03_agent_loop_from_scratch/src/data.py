from schemas import Product, Discount, User

products: list[Product] = [
    {"name": "Laptop", "price": 1000.00},
    {"name": "Camera", "price": 500.00},
    {"name": "Keyboard", "price": 350.00},
]

discounts: list[Discount] = [
    {"tier": "bronze", "discount_percentage": 5},
    {"tier": "silver", "discount_percentage": 20},
    {"tier": "gold", "discount_percentage": 30},
]

user: User = {
    "name": "Somnath Sardar",
    "email": "test@example.com",
    "tier": "gold",
}