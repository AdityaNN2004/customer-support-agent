from typing import Annotated, Any, Dict, List, Literal, Optional, TypedDict
from langgraph.graph.message import add_messages
 
class AgentState(TypedDict):
    messages: Annotated[List[Dict[str, Any]], add_messages]
    next_agent: Optional[Literal["faq", "order", "refund"]]
    order_id: Optional[str]
    refund_status: Optional[str]
    extracted_entities: Optional[Dict[str, Any]]