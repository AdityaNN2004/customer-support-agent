# src/agents/refund.py
# import re
from src.tools.refund_tools import check_order_age, process_refund
from src.utils.order_utils import extract_order_id
from src.utils.logger import logger

def refund_agent(state):
    logger.info("Entered Refund_Agent")
    print("--- REFUND AGENT: Checking eligibility ---")
    
    last_message = state["messages"][-1]
    query = last_message.content if hasattr(last_message, 'content') else last_message.get('content', '')
    
    # Use the enhanced order ID extractor
    order_id = extract_order_id(query)
    
    if not order_id:
        logger.warning("No order ID found in refund query.")
        print("⚠️ No order ID found in refund query.")
        return {
            "order_id": None,
            "refund_status": "error_no_order",
            "messages": [{"role": "system", "content": "No valid order number found in your request."}]
        }
    
    print(f"🔍 Extracted Order ID for refund: {order_id}")
    logger.info(f"Extracted order ID: {order_id}")
    
    is_eligible = check_order_age(order_id)
    
    if is_eligible:
        success = process_refund(order_id)
        if success is True:
            status = "approved"
            log_msg = f"✅ Refund approved for {order_id}. Pending record created."
        else:
            status = "error_processing"
            log_msg = f"⚠️ Refund for {order_id} could not be processed (duplicate or DB error)."
    else:
        status = "denied_past_window"
        log_msg = f"❌ Refund denied for {order_id}. Order is older than 30 days."
    
    print(log_msg)
    logger.info(log_msg)
    logger.info("Exiting Refund_Agent")
    
    return {
        "order_id": order_id,
        "refund_status": status,
        "messages": [{"role": "system", "content": log_msg}]
    }