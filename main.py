
import random
from faker import Faker
from fastapi import FastAPI

app = FastAPI(title="North Indian Restaurant Order API")
fake = Faker("en_IN")

MENU = [
    {"name": "Paneer Butter Masala", "cost": 260},
    {"name": "Butter Naan", "cost": 55},
    {"name": "Dal Makhani", "cost": 220},
    {"name": "Chicken Biryani", "cost": 320},
    {"name": "Garlic Naan", "cost": 70},
    {"name": "Tandoori Roti", "cost": 35},
    {"name": "Malai Kofta", "cost": 270},
    {"name": "Gulab Jamun (2 pcs)", "cost": 90},
    {"name": "Masala Chaas", "cost": 60},
]

@app.get("/")
def health_check():
    return {"status": "API is running and updated. Visit /api/order for random order data."}

@app.get("/api/order")
def generate_order():
    selected_items = random.sample(MENU, k=random.randint(2, 5))
    order_details = []
    grand_total = 0

    for idx, item in enumerate(selected_items, start=1):
        qty = random.randint(1, 3)
        price = item["cost"] * qty
        grand_total += price
        order_details.append({
            "SlNo": idx,
            "ItemName": item["name"],
            "Cost": item["cost"],
            "Quantity": qty,
            "Price": price
        })

    return {
        "order_number": f"ORD-{random.randint(100000, 999999)}",
        "customer_name": fake.name(),
        "address": fake.address().replace("\n", ", "),
        "order_details": order_details,
        "total_bill": grand_total
    }


