import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

# Product catalog (you can expand this)
products = [
    {"ProductID": "P001", "ProductName": "Laptop", "Category": "Electronics", "UnitPrice": 800},
    {"ProductID": "P002", "ProductName": "Smartphone", "Category": "Electronics", "UnitPrice": 600},
    {"ProductID": "P003", "ProductName": "Headphones", "Category": "Electronics", "UnitPrice": 150},
    {"ProductID": "P004", "ProductName": "T-Shirt", "Category": "Fashion", "UnitPrice": 30},
    {"ProductID": "P005", "ProductName": "Jeans", "Category": "Fashion", "UnitPrice": 50},
    {"ProductID": "P006", "ProductName": "Shoes", "Category": "Fashion", "UnitPrice": 90},
    {"ProductID": "P007", "ProductName": "Organic Apples", "Category": "Groceries", "UnitPrice": 5},
    {"ProductID": "P008", "ProductName": "Milk", "Category": "Groceries", "UnitPrice": 2},
    {"ProductID": "P009", "ProductName": "Bread", "Category": "Groceries", "UnitPrice": 3},
    {"ProductID": "P010", "ProductName": "Shampoo", "Category": "Beauty", "UnitPrice": 12},
    {"ProductID": "P011", "ProductName": "Perfume", "Category": "Beauty", "UnitPrice": 70},
    {"ProductID": "P012", "ProductName": "Sofa", "Category": "Home", "UnitPrice": 1200},
    {"ProductID": "P013", "ProductName": "Dining Table", "Category": "Home", "UnitPrice": 1500},
]

# Payment methods
payment_methods = ["Credit Card", "Debit Card", "UPI", "Wallet", "Cash"]

# Generate dataset
data = []
for i in range(50000):  # 50k transactions
    product = random.choice(products)
    quantity = random.randint(1, 5)
    total_amount = product["UnitPrice"] * quantity
    
    record = {
        "TransactionID": f"T{i+1:05d}",
        "CustomerID": fake.uuid4(),
        "CustomerName": fake.name(),
        "Gender": random.choice(["Male", "Female"]),
        "AgeGroup": random.choice(["18-25", "26-35", "36-45", "46-60", "60+"]),
        "City": fake.city(),
        "Country": fake.country(),
        "PurchaseDate": fake.date_between(start_date="-1y", end_date="today"),
        "ProductID": product["ProductID"],
        "ProductName": product["ProductName"],
        "Category": product["Category"],
        "Quantity": quantity,
        "UnitPrice": product["UnitPrice"],
        "TotalAmount": round(total_amount, 2),
        "PaymentMethod": random.choice(payment_methods),
    }
    data.append(record)

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv("retail_pos_sales.csv", index=False)

print("✅ Retail POS dataset saved as retail_pos_sales.csv")
