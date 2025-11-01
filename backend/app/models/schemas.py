from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import datetime
from enum import Enum

class ProductCategory(str, Enum):
    ELECTRONICS = "electronics"
    CLOTHING = "clothing"
    FOOD = "food"
    HOME = "home"
    SPORTS = "sports"

class Product(BaseModel):
    id: str
    name: str
    category: ProductCategory
    stock_quantity: int
    reorder_point: int
    unit_cost: float
    selling_price: float
    supplier_id: Optional[str] = None
    annual_demand: Optional[int] = 1000

class InventoryLevel(BaseModel):
    product_id: str
    current_stock: int
    reorder_point: int
    safety_stock: int
    last_updated: datetime

class SalesRecord(BaseModel):
    id: Optional[str] = None
    product_id: str
    quantity: int
    sale_date: datetime
    revenue: float

class DemandForecast(BaseModel):
    product_id: str
    forecast_date: datetime
    predicted_demand: float
    confidence_interval: Dict[str, float]
    factors: List[str]

class PurchaseOrder(BaseModel):
    id: Optional[str] = None
    product_id: str
    supplier_id: str
    quantity: int
    unit_price: float
    total_cost: float
    order_date: datetime
    expected_delivery: datetime
    status: str = "pending"

class AgentRequest(BaseModel):
    query: str
    context: Optional[Dict] = None

class AgentResponse(BaseModel):
    agent_type: str
    response: str
    data: Optional[Dict] = None
    recommendations: List[str] = []

