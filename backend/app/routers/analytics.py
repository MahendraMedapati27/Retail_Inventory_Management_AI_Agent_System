from fastapi import APIRouter, HTTPException
from typing import Optional
from ..database.supabase_client import supabase_db
from ..tools.analytics_tools import calculate_kpis, generate_abc_analysis
from ..tools.optimization_tools import calculate_stock_turnover

router = APIRouter()

@router.get("/kpis")
async def get_kpis():
    """Get key performance indicators"""
    try:
        sales_data = await supabase_db.get_sales_history(days=90)
        inventory_data = await supabase_db.get_inventory_levels()
        
        kpis = calculate_kpis(sales_data, inventory_data)
        return kpis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/abc-analysis")
async def get_abc_analysis():
    """Get ABC analysis of products"""
    try:
        products = await supabase_db.get_products()
        sales_data = await supabase_db.get_sales_history(days=365)
        
        analysis = generate_abc_analysis(products, sales_data)
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/turnover")
async def get_stock_turnover():
    """Get inventory turnover metrics"""
    try:
        sales_data = await supabase_db.get_sales_history(days=365)
        inventory_data = await supabase_db.get_inventory_levels()
        
        turnover = calculate_stock_turnover(sales_data, inventory_data)
        return turnover
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/sales-history")
async def get_sales_history(product_id: Optional[str] = None, days: int = 90):
    """Get sales history"""
    try:
        sales = await supabase_db.get_sales_history(product_id=product_id, days=days)
        return {
            "count": len(sales),
            "data": sales
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

