from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from ..config import settings
from ..database.supabase_client import supabase_db
import json
from datetime import datetime, timedelta

class ProcurementAgent:
    def __init__(self):
        self.llm = None
        if settings.GROQ_API_KEY:
            try:
                self.llm = ChatGroq(
                    temperature=0.1,
                    model_name=settings.GROQ_MODEL,
                    groq_api_key=settings.GROQ_API_KEY
                )
            except Exception as e:
                print(f"Error initializing Groq client: {e}")
                self.llm = None
    
    async def process(self, query: str) -> dict:
        """Process procurement automation requests"""
        if not self.llm:
            return {
                "agent": "procurement_agent",
                "analysis": "Groq API key not configured. Please set GROQ_API_KEY in environment variables to use AI features.",
                "procurement_plan": {},
                "purchase_orders": []
            }
        
        system_prompt = """You are an automated procurement specialist.
        Automate purchase order generation based on:
        - Inventory levels below reorder points
        - Demand forecasts
        - Supplier lead times
        - Price negotiations
        - Supplier reliability
        
        Generate purchase orders and supplier recommendations."""
        
        try:
            # Get products needing reorder
            products = await supabase_db.get_products()
            suppliers = await supabase_db.get_suppliers()
            
            low_stock_products = [p for p in products if p.get('stock_quantity', 0) <= p.get('reorder_point', 0)]
            
            procurement_plan = self._generate_procurement_plan(low_stock_products, suppliers)
            
            context = f"""
            Products Needing Reorder: {len(low_stock_products)}
            Available Suppliers: {len(suppliers)}
            Procurement Plan: {json.dumps(procurement_plan, default=str)}
            
            User Query: {query}
            """
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=context)
            ]
            
            response = self.llm.invoke(messages)
            
            return {
                "agent": "procurement_agent",
                "analysis": response.content,
                "procurement_plan": procurement_plan,
                "purchase_orders": self._create_purchase_orders(low_stock_products, suppliers)
            }
        except Exception as e:
            return {
                "agent": "procurement_agent",
                "analysis": f"Error processing procurement: {str(e)}",
                "procurement_plan": {},
                "purchase_orders": []
            }
    
    def _generate_procurement_plan(self, products: list, suppliers: list) -> dict:
        """Generate procurement plan"""
        plan = {
            "total_products": len(products),
            "total_suppliers": len(suppliers),
            "estimated_cost": sum(p.get('unit_cost', 0) * (p.get('reorder_point', 0) * 2) for p in products),
            "priority_orders": []
        }
        
        for product in products[:5]:  # Top 5 priority
            plan["priority_orders"].append({
                "product_id": product.get('id', 'unknown'),
                "product_name": product.get('name', 'Unknown'),
                "current_stock": product.get('stock_quantity', 0),
                "order_quantity": product.get('reorder_point', 0) * 2,
                "urgency": "high" if product.get('stock_quantity', 0) < product.get('reorder_point', 0) * 0.5 else "medium"
            })
        
        return plan
    
    def _create_purchase_orders(self, products: list, suppliers: list) -> list:
        """Create automated purchase orders"""
        orders = []
        for product in products[:3]:  # Auto-create top 3
            if suppliers:
                supplier = suppliers[0]  # Simple: pick first supplier
                order = {
                    "product_id": product.get('id', 'unknown'),
                    "supplier_id": supplier.get('id', 'unknown'),
                    "quantity": product.get('reorder_point', 0) * 2,
                    "unit_price": product.get('unit_cost', 0),
                    "total_cost": product.get('unit_cost', 0) * product.get('reorder_point', 0) * 2,
                    "order_date": datetime.now().isoformat(),
                    "expected_delivery": (datetime.now() + timedelta(days=7)).isoformat(),
                    "status": "pending"
                }
                orders.append(order)
        return orders

procurement_agent = ProcurementAgent()

