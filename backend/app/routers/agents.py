from fastapi import APIRouter, HTTPException
from ..models.schemas import AgentRequest, AgentResponse
from ..agents.supervisor import supervisor_agent
from ..agents.demand_forecaster import demand_forecaster_agent
from ..agents.inventory_optimizer import inventory_optimizer_agent
from ..agents.procurement_agent import procurement_agent
from ..agents.logistics_router import logistics_router_agent
from typing import Optional

router = APIRouter()

@router.post("/query", response_model=AgentResponse)
async def query_agent(request: AgentRequest):
    """Send query to AI agent system"""
    try:
        result = await supervisor_agent.process_query(request.query)
        
        # Extract response from agent responses
        agent_responses = result.get("agent_responses", {})
        
        if not agent_responses:
            return AgentResponse(
                agent_type="supervisor",
                response="I can help you with inventory management. What would you like to know?",
                data=None,
                recommendations=[]
            )
        
        # Get the first agent response
        agent_key = list(agent_responses.keys())[0]
        agent_data = agent_responses[agent_key]
        
        return AgentResponse(
            agent_type=agent_data.get("agent", "unknown"),
            response=agent_data.get("analysis", ""),
            data=agent_data.get("forecast_data") or agent_data.get("optimization_data") or agent_data.get("procurement_plan") or agent_data.get("routing_plan"),
            recommendations=agent_data.get("recommendations", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/forecast")
async def demand_forecast(request: AgentRequest):
    """Get demand forecast"""
    try:
        result = await demand_forecaster_agent.process(request.query)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/optimize")
async def optimize_inventory(request: AgentRequest):
    """Optimize inventory levels"""
    try:
        result = await inventory_optimizer_agent.process(request.query)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/procure")
async def automate_procurement(request: AgentRequest):
    """Automate procurement"""
    try:
        result = await procurement_agent.process(request.query)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/route")
async def optimize_logistics(request: AgentRequest):
    """Optimize logistics routing"""
    try:
        result = await logistics_router_agent.process(request.query)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

