# src/agents/order.py
from src.tools.order_tools import fetch_order_details
from src.utils.order_utils import extract_order_id
from src.utils.logger import logger

def order_agent(state):
    logger.info("Entered Order_Agent")
    print("--- ORDER AGENT: Fetching data from DB ---")
    
    last_message = state["messages"][-1]
    query = last_message.content if hasattr(last_message, 'content') else last_message.get('content', '')
    
    # Use the enhanced order ID extractor (supports multiple formats)
    order_id = extract_order_id(query)
    
    if not order_id:
        logger.warning("No order ID found in order query.")
        print("⚠️ No order ID found in query.")
        return {
            "order_id": None,
            "extracted_entities": {"error": "No valid order number found."}
        }
    
    print(f"🔍 Extracted Order ID: {order_id}")
    logger.info(f"Extracted order ID: {order_id}")
    
    # Call the database tool
    details = fetch_order_details(order_id)
    print(f"📦 Tool returned: {details}")
    logger.info(f"Tool returned: {details}")
    
    logger.info("Exiting Order_Agent")
    return {
        "order_id": order_id,
        "extracted_entities": details
    }