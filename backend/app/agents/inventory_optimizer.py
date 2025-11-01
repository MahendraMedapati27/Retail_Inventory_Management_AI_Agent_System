from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from ..config import settings
from ..database.supabase_client import supabase_db
from ..tools.optimization_tools import calculate_optimal_stock_levels
import json

class InventoryOptimizerAgent:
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
        """Process inventory optimization requests"""
        if not self.llm:
            return {
                "agent": "inventory_optimizer",
                "analysis": "Groq API key not configured. Please set GROQ_API_KEY in environment variables to use AI features.",
                "optimization_data": {},
                "recommendations": []
            }
        
        system_prompt = """You are an inventory optimization specialist.
        Your goal is to minimize costs while preventing stockouts.
        Analyze inventory levels and calculate optimal:
        - Reorder points
        - Safety stock levels
        - Economic Order Quantities (EOQ)
        - Stock turnover ratios
        
        Provide data-driven recommendations to optimize inventory."""
        
        try:
            # Get current inventory
            inventory_data = await supabase_db.get_inventory_levels()
            products = await supabase_db.get_products()
            
            # Calculate optimal levels
            optimization_results = calculate_optimal_stock_levels(inventory_data, products)
            
            context = f"""
            Current Inventory Status:
            - Products tracked: {len(products)}
            - Optimization Analysis: {json.dumps(optimization_results, default=str)}
            
            User Query: {query}
            """
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=context)
            ]
            
            response = self.llm.invoke(messages)
            
            return {
                "agent": "inventory_optimizer",
                "analysis": response.content,
                "optimization_data": optimization_results,
                "recommendations": self._extract_actions(response.content)
            }
        except Exception as e:
            return {
                "agent": "inventory_optimizer",
                "analysis": f"Error processing optimization: {str(e)}",
                "optimization_data": {},
                "recommendations": []
            }
    
    def _extract_actions(self, content: str) -> list:
        actions = []
        lines = content.split('\n')
        for line in lines:
            if any(keyword in line.lower() for keyword in ['action', 'reorder', 'adjust', 'increase', 'decrease']):
                actions.append(line.strip())
        return actions[:5]

inventory_optimizer_agent = InventoryOptimizerAgent()

