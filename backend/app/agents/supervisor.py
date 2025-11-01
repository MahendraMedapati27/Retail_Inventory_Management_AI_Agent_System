from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, Sequence
import operator
from ..config import settings

class SupervisorState(TypedDict):
    messages: Annotated[Sequence[HumanMessage], operator.add]
    next_agent: str
    agent_responses: dict

class SupervisorAgent:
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
        self.graph = self._create_graph()
    
    def _create_graph(self):
        workflow = StateGraph(SupervisorState)
        
        workflow.add_node("supervisor", self.route_query)
        workflow.add_node("demand_forecaster", self.call_forecaster)
        workflow.add_node("inventory_optimizer", self.call_optimizer)
        workflow.add_node("procurement_agent", self.call_procurement)
        workflow.add_node("logistics_router", self.call_logistics)
        
        workflow.set_entry_point("supervisor")
        
        workflow.add_conditional_edges(
            "supervisor",
            self.determine_next_agent,
            {
                "demand_forecaster": "demand_forecaster",
                "inventory_optimizer": "inventory_optimizer",
                "procurement_agent": "procurement_agent",
                "logistics_router": "logistics_router",
                "end": END
            }
        )
        
        workflow.add_edge("demand_forecaster", END)
        workflow.add_edge("inventory_optimizer", END)
        workflow.add_edge("procurement_agent", END)
        workflow.add_edge("logistics_router", END)
        
        return workflow.compile()
    
    def route_query(self, state: SupervisorState) -> SupervisorState:
        """Analyze query and route to appropriate agent"""
        if not self.llm:
            state["next_agent"] = "end"
            return state
        
        system_prompt = """You are a supervisor agent for a retail inventory management system.
        Analyze the user query and determine which specialized agent should handle it:
        
        - demand_forecaster: For demand prediction, trend analysis, seasonality questions
        - inventory_optimizer: For stock level optimization, reorder point calculations
        - procurement_agent: For supplier selection, purchase order generation
        - logistics_router: For delivery routing, warehouse optimization
        
        Respond with ONLY the agent name, nothing else."""
        
        try:
            messages = [
                SystemMessage(content=system_prompt),
                state["messages"][-1]
            ]
            
            response = self.llm.invoke(messages)
            agent_name = response.content.strip().lower()
            
            state["next_agent"] = agent_name
            return state
        except Exception as e:
            print(f"Error in route_query: {e}")
            state["next_agent"] = "end"
            return state
    
    def determine_next_agent(self, state: SupervisorState) -> str:
        """Determine which agent to call next"""
        agent = state.get("next_agent", "end")
        if agent in ["demand_forecaster", "inventory_optimizer", "procurement_agent", "logistics_router"]:
            return agent
        return "end"
    
    async def call_forecaster(self, state: SupervisorState) -> SupervisorState:
        from .demand_forecaster import demand_forecaster_agent
        try:
            response = await demand_forecaster_agent.process(state["messages"][-1].content)
            if "agent_responses" not in state:
                state["agent_responses"] = {}
            state["agent_responses"]["forecaster"] = response
        except Exception as e:
            print(f"Error calling forecaster: {e}")
            if "agent_responses" not in state:
                state["agent_responses"] = {}
            state["agent_responses"]["forecaster"] = {"error": str(e)}
        return state
    
    async def call_optimizer(self, state: SupervisorState) -> SupervisorState:
        from .inventory_optimizer import inventory_optimizer_agent
        try:
            response = await inventory_optimizer_agent.process(state["messages"][-1].content)
            if "agent_responses" not in state:
                state["agent_responses"] = {}
            state["agent_responses"]["optimizer"] = response
        except Exception as e:
            print(f"Error calling optimizer: {e}")
            if "agent_responses" not in state:
                state["agent_responses"] = {}
            state["agent_responses"]["optimizer"] = {"error": str(e)}
        return state
    
    async def call_procurement(self, state: SupervisorState) -> SupervisorState:
        from .procurement_agent import procurement_agent
        try:
            response = await procurement_agent.process(state["messages"][-1].content)
            if "agent_responses" not in state:
                state["agent_responses"] = {}
            state["agent_responses"]["procurement"] = response
        except Exception as e:
            print(f"Error calling procurement: {e}")
            if "agent_responses" not in state:
                state["agent_responses"] = {}
            state["agent_responses"]["procurement"] = {"error": str(e)}
        return state
    
    async def call_logistics(self, state: SupervisorState) -> SupervisorState:
        from .logistics_router import logistics_router_agent
        try:
            response = await logistics_router_agent.process(state["messages"][-1].content)
            if "agent_responses" not in state:
                state["agent_responses"] = {}
            state["agent_responses"]["logistics"] = response
        except Exception as e:
            print(f"Error calling logistics: {e}")
            if "agent_responses" not in state:
                state["agent_responses"] = {}
            state["agent_responses"]["logistics"] = {"error": str(e)}
        return state
    
    async def process_query(self, query: str) -> dict:
        """Process user query through agent system"""
        initial_state = {
            "messages": [HumanMessage(content=query)],
            "next_agent": "",
            "agent_responses": {}
        }
        
        try:
            result = await self.graph.ainvoke(initial_state)
            return result
        except Exception as e:
            print(f"Error processing query: {e}")
            return {
                "messages": [HumanMessage(content=query)],
                "next_agent": "end",
                "agent_responses": {"error": str(e)}
            }

supervisor_agent = SupervisorAgent()

