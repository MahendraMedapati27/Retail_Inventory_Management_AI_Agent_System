from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from ..config import settings
from ..database.supabase_client import supabase_db
from ..tools.forecasting_tools import forecast_demand
import json

class DemandForecasterAgent:
    def __init__(self):
        self.llm = None
        if settings.GROQ_API_KEY:
            try:
                self.llm = ChatGroq(
                    temperature=0.2,
                    model_name=settings.GROQ_MODEL,
                    groq_api_key=settings.GROQ_API_KEY
                )
            except Exception as e:
                print(f"Error initializing Groq client: {e}")
                self.llm = None
    
    async def process(self, query: str) -> dict:
        """Process demand forecasting requests"""
        if not self.llm:
            return {
                "agent": "demand_forecaster",
                "analysis": "Groq API key not configured. Please set GROQ_API_KEY in environment variables to use AI features.",
                "forecast_data": {},
                "recommendations": []
            }
        
        system_prompt = """You are a demand forecasting expert for retail inventory.
        Analyze historical sales data, identify trends, seasonality, and predict future demand.
        Consider factors like:
        - Historical sales patterns
        - Seasonal variations
        - Market trends
        - Special events (holidays, promotions)
        
        Provide actionable insights and recommendations."""
        
        try:
            # Get sales history
            sales_data = await supabase_db.get_sales_history(days=180)
            
            # Generate forecast
            forecast_results = await forecast_demand(sales_data)
            
            context = f"""
            Historical Sales Data Summary:
            - Total records: {len(sales_data)}
            - Forecast Results: {json.dumps(forecast_results, default=str)}
            
            User Query: {query}
            """
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=context)
            ]
            
            response = self.llm.invoke(messages)
            
            return {
                "agent": "demand_forecaster",
                "analysis": response.content,
                "forecast_data": forecast_results,
                "recommendations": self._extract_recommendations(response.content)
            }
        except Exception as e:
            return {
                "agent": "demand_forecaster",
                "analysis": f"Error processing forecast: {str(e)}",
                "forecast_data": {},
                "recommendations": []
            }
    
    def _extract_recommendations(self, content: str) -> list:
        """Extract actionable recommendations from response"""
        # Simple extraction - in production, use more sophisticated NLP
        recommendations = []
        lines = content.split('\n')
        for line in lines:
            if any(keyword in line.lower() for keyword in ['recommend', 'should', 'consider', 'suggest']):
                recommendations.append(line.strip())
        return recommendations[:5]  # Top 5 recommendations

demand_forecaster_agent = DemandForecasterAgent()

