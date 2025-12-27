from langgraph.graph import StateGraph, END
from backend.state import GraphState
from backend.intent import detect_intent
from backend.agents import (
    immigration_agent,
    education_agent,
    jobs_agent,
    general_agent,
)

def route_by_intent(state: GraphState):
    return state["intent"]

graph = StateGraph(GraphState)

graph.add_node("intent", detect_intent)
graph.add_node("immigration", immigration_agent)
graph.add_node("education", education_agent)
graph.add_node("jobs", jobs_agent)
graph.add_node("general", general_agent)

graph.set_entry_point("intent")

graph.add_conditional_edges(
    "intent",
    route_by_intent,
    {
        "immigration": "immigration",
        "education": "education",
        "jobs": "jobs",
        "general": "general",
    },
)

graph.add_edge("immigration", END)
graph.add_edge("education", END)
graph.add_edge("jobs", END)
graph.add_edge("general", END)

immigration_graph = graph.compile()
