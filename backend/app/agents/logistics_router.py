from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from ..config import settings
import json

class LogisticsRouterAgent:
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
        """Process logistics routing optimization"""
        if not self.llm:
            return {
                "agent": "logistics_router",
                "analysis": "Groq API key not configured. Please set GROQ_API_KEY in environment variables to use AI features.",
                "routing_plan": {},
                "recommendations": []
            }
        
        system_prompt = """You are a logistics optimization expert.
        Optimize delivery routes and warehouse operations for:
        - Fastest delivery times
        - Minimum transportation costs
        - Optimal warehouse locations
        - Load balancing across facilities
        - Real-time route adjustments
        
        Provide routing recommendations and delivery schedules."""
        
        try:
            # Simulate warehouse and delivery data
            logistics_data = self._get_logistics_data()
            
            routing_plan = self._optimize_routes(logistics_data)
            
            context = f"""
            Logistics Data:
            {json.dumps(logistics_data, indent=2)}
            
            Routing Optimization:
            {json.dumps(routing_plan, indent=2)}
            
            User Query: {query}
            """
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=context)
            ]
            
            response = self.llm.invoke(messages)
            
            return {
                "agent": "logistics_router",
                "analysis": response.content,
                "routing_plan": routing_plan,
                "recommendations": self._extract_logistics_actions(response.content)
            }
        except Exception as e:
            return {
                "agent": "logistics_router",
                "analysis": f"Error processing logistics: {str(e)}",
                "routing_plan": {},
                "recommendations": []
            }
    
    def _get_logistics_data(self) -> dict:
        """Get logistics data (mock for demo)"""
        return {
            "warehouses": [
                {"id": "WH001", "location": "New York", "capacity": 10000, "current_stock": 7500},
                {"id": "WH002", "location": "Chicago", "capacity": 8000, "current_stock": 5000},
                {"id": "WH003", "location": "Los Angeles", "capacity": 12000, "current_stock": 9000}
            ],
            "pending_deliveries": 45,
            "average_delivery_time": "2.5 days",
            "active_routes": 12
        }
    
    def _optimize_routes(self, logistics_data: dict) -> dict:
        """Optimize delivery routes"""
        return {
            "optimal_routes": [
                {
                    "route_id": "R001",
                    "origin": "WH001",
                    "destinations": ["Store A", "Store B", "Store C"],
                    "estimated_time": "4 hours",
                    "distance": "120 km",
                    "priority": "high"
                },
                {
                    "route_id": "R002",
                    "origin": "WH002",
                    "destinations": ["Store D", "Store E"],
                    "estimated_time": "3 hours",
                    "distance": "85 km",
                    "priority": "medium"
                }
            ],
            "cost_savings": "15% compared to current routes",
            "delivery_improvement": "20% faster average delivery"
        }
    
    def _extract_logistics_actions(self, content: str) -> list:
        actions = []
        lines = content.split('\n')
        for line in lines:
            if any(keyword in line.lower() for keyword in ['route', 'deliver', 'optimize', 'transfer', 'dispatch']):
                actions.append(line.strip())
        return actions[:5]

logistics_router_agent = LogisticsRouterAgent()

