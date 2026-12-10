"""Generate a realistic synthetic retail sales dataset -> data/retail_sales.csv"""
import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)

N = 20000
products = {
    "Electronics": [("Smartphone", 18000), ("Headphones", 2500), ("Smartwatch", 6000), ("Tablet", 22000)],
    "Clothing":    [("T-Shirt", 600), ("Jeans", 1800), ("Jacket", 3500), ("Sneakers", 2800)],
    "Home":        [("Mixer Grinder", 3200), ("Bedsheet Set", 1500), ("Lamp", 900), ("Cookware Set", 4000)],
    "Grocery":     [("Rice 5kg", 450), ("Cooking Oil 1L", 180), ("Tea Pack", 250), ("Snacks Box", 320)],
    "Beauty":      [("Face Wash", 280), ("Perfume", 1800), ("Moisturizer", 450), ("Shampoo", 350)],
}
regions = {
    "North": ["Delhi", "Noida", "Lucknow", "Chandigarh"],
    "South": ["Bengaluru", "Chennai", "Hyderabad", "Kochi"],
    "West":  ["Mumbai", "Pune", "Ahmedabad", "Jaipur"],
    "East":  ["Kolkata", "Bhubaneswar", "Patna", "Guwahati"],
}
segments = ["Consumer", "Corporate", "Small Business"]
payments = ["UPI", "Card", "Cash", "Net Banking"]

dates = pd.to_datetime(rng.choice(pd.date_range("2024-01-01", "2025-12-31"), N))
cats = rng.choice(list(products), N, p=[0.2, 0.25, 0.2, 0.2, 0.15])
rows = []
for d, c in zip(dates, cats):
    name, price = products[c][rng.integers(len(products[c]))]
    region = rng.choice(list(regions))
    city = rng.choice(regions[region])
    qty = int(rng.integers(1, 6))
    discount = float(rng.choice([0, 0, 0.05, 0.1, 0.15, 0.2]))
    seasonal = 1.0 + (0.25 if d.month in (10, 11, 12) else 0)  # festive uplift
    unit_price = round(price * rng.uniform(0.95, 1.05) * seasonal, 2)
    sales = round(unit_price * qty * (1 - discount), 2)
    margin = rng.uniform(0.08, 0.35)
    rows.append({
        "order_id": f"ORD{100000 + len(rows)}",
        "order_date": d.date(),
        "customer_id": f"CUST{rng.integers(1000, 5000)}",
        "segment": rng.choice(segments),
        "region": region,
        "city": city,
        "category": c,
        "product": name,
        "quantity": qty,
        "unit_price": unit_price,
        "discount": discount,
        "payment_method": rng.choice(payments),
        "sales": sales,
        "profit": round(sales * margin, 2),
    })

df = pd.DataFrame(rows)
out = Path(__file__).resolve().parents[1] / "data" / "retail_sales.csv"
df.to_csv(out, index=False)
print(f"Saved {len(df):,} rows -> {out}")
