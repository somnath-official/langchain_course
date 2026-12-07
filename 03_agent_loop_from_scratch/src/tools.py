from langchain.tools import tool
from schemas import Discount, Product, User
from data import discounts, products, user

@tool
def get_all_discounts() -> list[Discount]:
    """Get the list of available discounts"""
    return discounts

@tool
def apply_discount_by_tier(price: float, tier: str) -> float:
    """Apply the discount on the given price based on the tier"""
    
    discount_percentage = 0

    for discount in discounts:
        if discount['tier'].lower() == tier.lower():
            discount_percentage = discount['discount_percentage']
    
    discount = price * (discount_percentage / 100)

    return price - discount

@tool
def get_all_products() -> list[Product]:
    """Get the list of products"""
    return products

@tool
def get_product_by_name(name: str) -> Product | None:
    """Get a single product by its name"""

    for item in products:
        if item['name'].lower() == name.lower():
            return item

    return None

@tool
def get_current_user() -> User:
    """Get the curent user"""
    return user

available_tools = [
    get_all_discounts,
    apply_discount_by_tier,
    get_all_products,
    get_product_by_name,
    get_current_user
]
tool_dictionary = {t.name: t for t in available_tools}