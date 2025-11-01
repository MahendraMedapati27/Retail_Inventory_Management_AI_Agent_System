"""
Seed database with sample data
"""

from supabase import create_client
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
import random

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", "backend", ".env"))

def seed_data():
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    
    if not url or not key:
        print("ERROR: SUPABASE_URL and SUPABASE_KEY must be set in environment variables or .env file")
        return
    
    try:
        client = create_client(url, key)
        print("✓ Connected to Supabase")
    except Exception as e:
        print(f"ERROR: Failed to connect to Supabase: {e}")
        return
    
    print("Seeding database with sample data...")
    
    # Sample categories
    categories = ["electronics", "clothing", "food", "home", "sports"]
    
    # Create suppliers
    suppliers = [
        {
            "name": "Tech Supplies Inc",
            "contact_email": "contact@techsupplies.com",
            "contact_phone": "+1-555-0101",
            "lead_time_days": 5,
            "reliability_score": 0.98
        },
        {
            "name": "Fashion Wholesale",
            "contact_email": "orders@fashionwholesale.com",
            "contact_phone": "+1-555-0102",
            "lead_time_days": 7,
            "reliability_score": 0.95
        },
        {
            "name": "Food Distributors Ltd",
            "contact_email": "sales@fooddist.com",
            "contact_phone": "+1-555-0103",
            "lead_time_days": 3,
            "reliability_score": 0.97
        }
    ]
    
    print("Creating suppliers...")
    supplier_ids = []
    for supplier in suppliers:
        try:
            result = client.table("suppliers").insert(supplier).execute()
            if result.data and len(result.data) > 0:
                supplier_ids.append(result.data[0]["id"])
                print(f"  ✓ Created supplier: {supplier['name']}")
        except Exception as e:
            print(f"  ✗ Error creating supplier {supplier['name']}: {e}")
    
    # Create products
    products = []
    product_names = {
        "electronics": ["Laptop", "Smartphone", "Tablet", "Headphones", "Smart Watch"],
        "clothing": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Dress"],
        "food": ["Organic Cereal", "Pasta", "Olive Oil", "Coffee Beans", "Granola Bars"],
        "home": ["Pillow", "Blanket", "Table Lamp", "Picture Frame", "Candles"],
        "sports": ["Yoga Mat", "Dumbbells", "Running Shoes", "Water Bottle", "Resistance Bands"]
    }
    
    print("Creating products...")
    product_ids = []
    for category in categories:
        for name in product_names[category]:
            product = {
                "name": name,
                "category": category,
                "stock_quantity": random.randint(10, 200),
                "reorder_point": random.randint(15, 40),
                "unit_cost": round(random.uniform(5, 100), 2),
                "selling_price": round(random.uniform(10, 200), 2),
                "supplier_id": random.choice(supplier_ids) if supplier_ids else None,
                "annual_demand": random.randint(500, 5000)
            }
            try:
                result = client.table("products").insert(product).execute()
                if result.data and len(result.data) > 0:
                    product_ids.append(result.data[0]["id"])
                    print(f"  ✓ Created product: {name} ({category})")
            except Exception as e:
                print(f"  ✗ Error creating product {name}: {e}")
    
    # Create sales history
    print("Creating sales history...")
    sales_data = []
    for _ in range(500):
        product_id = random.choice(product_ids) if product_ids else None
        if not product_id:
            break
        quantity = random.randint(1, 20)
        unit_price = random.uniform(10, 200)
        sale = {
            "product_id": product_id,
            "quantity": quantity,
            "revenue": round(quantity * unit_price, 2),
            "sale_date": (datetime.now() - timedelta(days=random.randint(0, 180))).isoformat()
        }
        sales_data.append(sale)
    
    # Insert in batches
    batch_size = 50
    inserted_count = 0
    for i in range(0, len(sales_data), batch_size):
        batch = sales_data[i:i+batch_size]
        try:
            client.table("sales_history").insert(batch).execute()
            inserted_count += len(batch)
        except Exception as e:
            print(f"  ✗ Error inserting sales batch: {e}")
    
    if inserted_count > 0:
        print(f"  ✓ Created {inserted_count} sales records")
    
    # Create inventory records
    print("Creating inventory records...")
    inventory_count = 0
    for product_id in product_ids:
        inventory = {
            "product_id": product_id,
            "current_stock": random.randint(10, 200),
            "reorder_point": random.randint(15, 40),
            "safety_stock": random.randint(10, 30)
        }
        try:
            client.table("inventory").insert(inventory).execute()
            inventory_count += 1
        except Exception as e:
            print(f"  ✗ Error creating inventory record: {e}")
    
    if inventory_count > 0:
        print(f"  ✓ Created {inventory_count} inventory records")
    
    print("\n✅ Database seeded successfully!")
    print(f"   - Created {len(supplier_ids)} suppliers")
    print(f"   - Created {len(product_ids)} products")
    print(f"   - Created {inserted_count} sales records")
    print(f"   - Created {inventory_count} inventory records")

if __name__ == "__main__":
    seed_data()

