import math
from typing import List, Dict

def calculate_optimal_stock_levels(inventory_data: List[Dict], products: List[Dict]) -> Dict:
    """Calculate optimal stock levels using EOQ and safety stock formulas"""
    
    results = {
        "optimizations": [],
        "total_cost_savings": 0,
        "recommendations_count": 0
    }
    
    for product in products:
        try:
            product_id = product.get('id', 'unknown')
            current_stock = product.get('stock_quantity', 0)
            unit_cost = product.get('unit_cost', 10)
            annual_demand = product.get('annual_demand', 1000)
            
            # Economic Order Quantity (EOQ)
            holding_cost = unit_cost * 0.25  # 25% of unit cost per year
            ordering_cost = 50  # Fixed ordering cost
            
            eoq = math.sqrt((2 * annual_demand * ordering_cost) / holding_cost) if holding_cost > 0 else 100
            
            # Safety Stock (simplified)
            lead_time_days = 7
            daily_demand = annual_demand / 365
            demand_std_dev = daily_demand * 0.3  # Assume 30% variability
            service_level_z = 1.96  # 95% service level
            
            safety_stock = service_level_z * demand_std_dev * math.sqrt(lead_time_days)
            
            # Reorder Point
            reorder_point = (daily_demand * lead_time_days) + safety_stock
            
            optimization = {
                "product_id": product_id,
                "product_name": product.get('name', 'Unknown'),
                "current_stock": current_stock,
                "optimal_eoq": int(eoq),
                "safety_stock": int(safety_stock),
                "reorder_point": int(reorder_point),
                "status": "optimal" if current_stock >= safety_stock else "critical",
                "action_needed": current_stock < reorder_point
            }
            
            results["optimizations"].append(optimization)
            
            if optimization["action_needed"]:
                results["recommendations_count"] += 1
        except Exception as e:
            print(f"Error optimizing product {product.get('id', 'unknown')}: {e}")
            continue
    
    results["total_cost_savings"] = results["recommendations_count"] * 100  # Estimated
    
    return results

def calculate_stock_turnover(sales_data: List[Dict], inventory_data: List[Dict]) -> Dict:
    """Calculate inventory turnover ratios"""
    try:
        total_sales = sum(sale.get('quantity', 0) for sale in sales_data)
        total_inventory = sum(inv.get('current_stock', 0) for inv in inventory_data)
        
        turnover_ratio = total_sales / total_inventory if total_inventory > 0 else 0
        
        return {
            "turnover_ratio": round(turnover_ratio, 2),
            "total_sales": total_sales,
            "average_inventory": total_inventory,
            "days_of_inventory": int(365 / turnover_ratio) if turnover_ratio > 0 else 365,
            "performance": "excellent" if turnover_ratio > 6 else "good" if turnover_ratio > 4 else "needs_improvement"
        }
    except Exception as e:
        return {
            "turnover_ratio": 0,
            "total_sales": 0,
            "average_inventory": 0,
            "days_of_inventory": 365,
            "performance": "error",
            "error": str(e)
        }

