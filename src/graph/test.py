from typing import Literal
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

#state import
from src.state import AgentState

#agent import
from src.agents.faq import faq_agent
from src.agents.finalReply import final_reply_agent
from src.agents.order import order_agent
from src.agents.refund import refund_agent
from src.agents.triage import triage_agent
from src.agents.user import user_agent



def route_after_triage(state: AgentState) -> Literal["Faq_Agent", "Order_Agent", "Refund_Agent"]:
    """Reads triage output and matches it strictly to the registered node names."""
    selection = state.get("next_agent")
    
    if selection == "order":
        return "Order_Agent"
    elif selection == "refund":
        return "Refund_Agent"
    else:
        return "Faq_Agent"  # Safe default fallback Node

memory = MemorySaver()
graph_builder = StateGraph(AgentState)

graph_builder.add_node("User_Agent", user_agent)
graph_builder.add_node("Triage_Agent", triage_agent) 
graph_builder.add_node("Order_Agent", order_agent) 
graph_builder.add_node("Refund_Agent", refund_agent) 
graph_builder.add_node("Faq_Agent", faq_agent)  
graph_builder.add_node("Final_Reply_Agent", final_reply_agent)

graph_builder.add_edge(START, "User_Agent")
graph_builder.add_edge("User_Agent", "Triage_Agent")

graph_builder.add_conditional_edges(
    "Triage_Agent",
    route_after_triage,
    {
        "Faq_Agent": "Faq_Agent",
        "Order_Agent": "Order_Agent",
        "Refund_Agent": "Refund_Agent"
    }
)

graph_builder.add_edge("Faq_Agent", "Final_Reply_Agent")
graph_builder.add_edge("Refund_Agent", "Final_Reply_Agent")
graph_builder.add_edge("Order_Agent", "Final_Reply_Agent")

graph_builder.add_edge("Final_Reply_Agent", END)


graph = graph_builder.compile(checkpointer=memory)

graph_image_bytes = graph.get_graph().draw_mermaid_png()

with open("graph_workflow1.png", "wb") as f:
    f.write(graph_image_bytes)