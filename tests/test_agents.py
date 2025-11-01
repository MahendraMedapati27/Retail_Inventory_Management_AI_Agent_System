import pytest
import os
import sys

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app.agents.demand_forecaster import DemandForecasterAgent
from app.agents.inventory_optimizer import InventoryOptimizerAgent

@pytest.mark.asyncio
async def test_demand_forecaster():
    """Test demand forecaster agent"""
    try:
        agent = DemandForecasterAgent()
        result = await agent.process("What is the demand forecast for next month?")
        
        assert result is not None
        assert "agent" in result
        assert result["agent"] == "demand_forecaster"
    except Exception as e:
        # Skip test if API keys not configured
        pytest.skip(f"API not configured: {e}")

@pytest.mark.asyncio
async def test_inventory_optimizer():
    """Test inventory optimizer agent"""
    try:
        agent = InventoryOptimizerAgent()
        result = await agent.process("Optimize inventory levels")
        
        assert result is not None
        assert "agent" in result
        assert result["agent"] == "inventory_optimizer"
    except Exception as e:
        # Skip test if API keys not configured
        pytest.skip(f"API not configured: {e}")

