from fastapi import APIRouter, HTTPException
from typing import List, Optional
from ..models.schemas import Product, InventoryLevel
from ..database.supabase_client import supabase_db

router = APIRouter()

@router.get("/products", response_model=List[dict])
async def get_products(limit: int = 100):
    """Get all products"""
    try:
        products = await supabase_db.get_products(limit=limit)
        return products
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/products/{product_id}", response_model=dict)
async def get_product(product_id: str):
    """Get product by ID"""
    try:
        product = await supabase_db.get_product_by_id(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return product
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/products/{product_id}/stock")
async def update_stock(product_id: str, quantity: int):
    """Update product stock"""
    try:
        await supabase_db.update_product_stock(product_id, quantity)
        return {"message": "Stock updated successfully", "product_id": product_id, "new_quantity": quantity}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/levels", response_model=List[dict])
async def get_inventory_levels():
    """Get current inventory levels"""
    try:
        levels = await supabase_db.get_inventory_levels()
        return levels
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/low-stock")
async def get_low_stock_products():
    """Get products with low stock levels"""
    try:
        products = await supabase_db.get_products()
        low_stock = [p for p in products if p.get('stock_quantity', 0) <= p.get('reorder_point', 0)]
        return {
            "count": len(low_stock),
            "products": low_stock
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

