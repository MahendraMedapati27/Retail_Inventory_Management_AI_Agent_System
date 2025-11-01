from supabase import create_client, Client
from typing import Dict, List, Optional
import os
from dotenv import load_dotenv

load_dotenv()

class SupabaseDB:
    def __init__(self):
        self.client: Optional[Client] = None
        self._initialized = False
    
    def _ensure_initialized(self):
        """Initialize client only when needed"""
        if not self._initialized:
            url = os.getenv("SUPABASE_URL")
            key = os.getenv("SUPABASE_KEY")
            if not url or not key:
                self.client = None
                self._initialized = True
                return
            try:
                self.client = create_client(url, key)
                self._initialized = True
            except Exception as e:
                print(f"Error initializing Supabase client: {e}")
                self.client = None
                self._initialized = True
    
    # Products
    async def get_products(self, limit: int = 100) -> List[Dict]:
        self._ensure_initialized()
        if not self.client:
            return []
        try:
            response = self.client.table("products").select("*").limit(limit).execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting products: {e}")
            return []
    
    async def get_product_by_id(self, product_id: str) -> Optional[Dict]:
        self._ensure_initialized()
        if not self.client:
            return None
        try:
            response = self.client.table("products").select("*").eq("id", product_id).execute()
            return response.data[0] if response.data and len(response.data) > 0 else None
        except Exception as e:
            print(f"Error getting product by id: {e}")
            return None
    
    async def update_product_stock(self, product_id: str, quantity: int):
        self._ensure_initialized()
        if not self.client:
            raise ValueError("Supabase client not initialized. Please set SUPABASE_URL and SUPABASE_KEY in environment variables.")
        try:
            self.client.table("products").update({"stock_quantity": quantity}).eq("id", product_id).execute()
        except Exception as e:
            print(f"Error updating product stock: {e}")
            raise
    
    # Inventory
    async def get_inventory_levels(self) -> List[Dict]:
        self._ensure_initialized()
        if not self.client:
            return []
        try:
            response = self.client.table("inventory").select("*").execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting inventory levels: {e}")
            return []
    
    async def create_inventory_record(self, data: Dict):
        self._ensure_initialized()
        if not self.client:
            raise ValueError("Supabase client not initialized. Please set SUPABASE_URL and SUPABASE_KEY in environment variables.")
        try:
            self.client.table("inventory").insert(data).execute()
        except Exception as e:
            print(f"Error creating inventory record: {e}")
            raise
    
    # Sales History
    async def get_sales_history(self, product_id: Optional[str] = None, days: int = 90) -> List[Dict]:
        self._ensure_initialized()
        if not self.client:
            return []
        try:
            query = self.client.table("sales_history").select("*")
            if product_id:
                query = query.eq("product_id", product_id)
            response = query.limit(days * 10).execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting sales history: {e}")
            return []
    
    # Suppliers
    async def get_suppliers(self) -> List[Dict]:
        self._ensure_initialized()
        if not self.client:
            return []
        try:
            response = self.client.table("suppliers").select("*").execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting suppliers: {e}")
            return []
    
    async def get_supplier_by_id(self, supplier_id: str) -> Optional[Dict]:
        self._ensure_initialized()
        if not self.client:
            return None
        try:
            response = self.client.table("suppliers").select("*").eq("id", supplier_id).execute()
            return response.data[0] if response.data and len(response.data) > 0 else None
        except Exception as e:
            print(f"Error getting supplier by id: {e}")
            return None
    
    # Purchase Orders
    async def create_purchase_order(self, data: Dict):
        self._ensure_initialized()
        if not self.client:
            raise ValueError("Supabase client not initialized. Please set SUPABASE_URL and SUPABASE_KEY in environment variables.")
        try:
            response = self.client.table("purchase_orders").insert(data).execute()
            return response.data[0] if response.data and len(response.data) > 0 else None
        except Exception as e:
            print(f"Error creating purchase order: {e}")
            raise
    
    async def get_purchase_orders(self, status: Optional[str] = None) -> List[Dict]:
        self._ensure_initialized()
        if not self.client:
            return []
        try:
            query = self.client.table("purchase_orders").select("*")
            if status:
                query = query.eq("status", status)
            response = query.execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting purchase orders: {e}")
            return []
    
    # Demand Forecasts
    async def save_forecast(self, data: Dict):
        self._ensure_initialized()
        if not self.client:
            raise ValueError("Supabase client not initialized. Please set SUPABASE_URL and SUPABASE_KEY in environment variables.")
        try:
            self.client.table("demand_forecasts").insert(data).execute()
        except Exception as e:
            print(f"Error saving forecast: {e}")
            raise
    
    async def get_forecasts(self, product_id: Optional[str] = None) -> List[Dict]:
        self._ensure_initialized()
        if not self.client:
            return []
        try:
            query = self.client.table("demand_forecasts").select("*")
            if product_id:
                query = query.eq("product_id", product_id)
            response = query.order("forecast_date", desc=True).limit(100).execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error getting forecasts: {e}")
            return []

supabase_db = SupabaseDB()

