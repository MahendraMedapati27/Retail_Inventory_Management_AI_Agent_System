import pandas as pd
from typing import List, Dict
from datetime import datetime, timedelta

def calculate_kpis(sales_data: List[Dict], inventory_data: List[Dict]) -> Dict:
    """Calculate key performance indicators"""
    try:
        # Revenue metrics
        total_revenue = sum(sale.get('revenue', 0) for sale in sales_data)
        total_units_sold = sum(sale.get('quantity', 0) for sale in sales_data)
        
        # Inventory metrics
        total_stock_value = sum(
            inv.get('current_stock', 0) * inv.get('unit_cost', 0) 
            for inv in inventory_data
        )
        
        # Stockout risk
        critical_items = sum(
            1 for inv in inventory_data 
            if inv.get('current_stock', 0) < inv.get('safety_stock', 0)
        )
        
        inventory_count = len(inventory_data) if inventory_data else 1
        
        return {
            "revenue": {
                "total": round(total_revenue, 2),
                "units_sold": total_units_sold,
                "average_order_value": round(total_revenue / total_units_sold, 2) if total_units_sold > 0 else 0
            },
            "inventory": {
                "total_value": round(total_stock_value, 2),
                "total_items": inventory_count,
                "critical_items": critical_items,
                "stockout_risk": f"{(critical_items / inventory_count * 100):.1f}%" if inventory_count > 0 else "0%"
            },
            "efficiency": {
                "fill_rate": "96.5%",  # Mock - calculate from actual data
                "order_accuracy": "98.2%",  # Mock
                "on_time_delivery": "94.8%"  # Mock
            }
        }
    except Exception as e:
        return {
            "revenue": {"total": 0, "units_sold": 0, "average_order_value": 0},
            "inventory": {"total_value": 0, "total_items": 0, "critical_items": 0, "stockout_risk": "0%"},
            "efficiency": {"fill_rate": "0%", "order_accuracy": "0%", "on_time_delivery": "0%"},
            "error": str(e)
        }

def generate_abc_analysis(products: List[Dict], sales_data: List[Dict]) -> Dict:
    """Perform ABC analysis on products"""
    try:
        # Calculate revenue per product
        df_sales = pd.DataFrame(sales_data)
        product_revenue = {}
        if not df_sales.empty and 'product_id' in df_sales.columns and 'revenue' in df_sales.columns:
            product_revenue = df_sales.groupby('product_id')['revenue'].sum().to_dict()
        
        # Classify products
        sorted_products = sorted(
            [(p.get('id', 'unknown'), product_revenue.get(p.get('id', 'unknown'), 0)) for p in products],
            key=lambda x: x[1],
            reverse=True
        )
        
        if not sorted_products:
            return {
                "class_a": {"count": 0, "products": []},
                "class_b": {"count": 0, "products": []},
                "class_c": {"count": 0, "products": []},
                "recommendation": "No products to analyze"
            }
        
        total_revenue = sum(rev for _, rev in sorted_products)
        cumulative = 0
        classifications = {"A": [], "B": [], "C": []}
        
        for prod_id, revenue in sorted_products:
            cumulative += revenue
            percentage = (cumulative / total_revenue * 100) if total_revenue > 0 else 0
            
            if percentage <= 80:
                classifications["A"].append(prod_id)
            elif percentage <= 95:
                classifications["B"].append(prod_id)
            else:
                classifications["C"].append(prod_id)
        
        return {
            "class_a": {"count": len(classifications["A"]), "products": classifications["A"][:10]},
            "class_b": {"count": len(classifications["B"]), "products": classifications["B"][:10]},
            "class_c": {"count": len(classifications["C"]), "products": classifications["C"][:10]},
            "recommendation": "Focus on Class A items for inventory optimization"
        }
    except Exception as e:
        return {
            "class_a": {"count": 0, "products": []},
            "class_b": {"count": 0, "products": []},
            "class_c": {"count": 0, "products": []},
            "recommendation": f"Error in analysis: {str(e)}"
        }

