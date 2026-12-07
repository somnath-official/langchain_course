from typing import TypedDict

class Product(TypedDict):
    name: str
    price: float

class Discount(TypedDict):
    tier: str
    discount_percentage: float

class User(TypedDict):
    name: str
    email: str
    tier: str