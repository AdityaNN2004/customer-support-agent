# src/main.py
import sys
import os
from langchain_core.messages import HumanMessage


from src.graph.workflow import graph

import uuid

# In a real app, you'd get thread_id from the user session
THREAD_ID = str(uuid.uuid4())  # or "test-thread-1" for testing

def run_user_query(query: str, thread_id: str = THREAD_ID):
    config = {"configurable": {"thread_id": thread_id}}
    initial_state = {
        "messages": [HumanMessage(content=query)],
        "next_agent": "",
        "order_id": None,
        "extracted_entities": {},
        "refund_status": ""
    }
    final_state = graph.invoke(initial_state, config=config)
   
    final_reply = final_state["messages"][-1].content
    print(f"🤖 Assistant: {final_reply}")
    
    # 4. (Optional) Print the internal routing state for debugging
    print(f"🔍 Debug -> Route: {final_state.get('next_agent')} | Refund Status: {final_state.get('refund_status')}")
    
    return final_state

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 STARTING CUSTOMER SUPPORT AGENT TEST SUITE")
    print("=" * 60)
    
    # Test Case 1: Order Status (Should route to Order_Agent)
    run_user_query("Where is my order #ORD-10002?")
    print("-" * 60)
    
    # Test Case 2: Refund Denied (45 days old -> denied_past_window)
    run_user_query("I want my money back for order #ORD-10001")
    print("-" * 60)
    
    # Test Case 3: Refund Approved (5 days old -> approved + DB insert)
    run_user_query("Please refund order #ORD-10002")
    print("-" * 60)
    
    # Test Case 4: FAQ / Policy Question (Should route to FAQ_Agent)
    run_user_query("What is your return policy for damaged items?")
    print("-" * 60)
    
    # Test Case 5: Mixed / Edge Case (Product inquiry from Order)
    run_user_query("Can I return the lunch bag from order #ORD-10003?")
    print("-" * 60)
    
    print("✅ All tests completed.")