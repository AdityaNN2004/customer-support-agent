# src/agents/finalReply.py
from langchain_groq import ChatGroq
from src.config import Config
from src.utils.logger import logger

# Initialize the LLM once
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=Config.GROQ_API_KEY
)

def final_reply_agent(state):
    logger.info("Entered in Final_Reply_Agent")
    print("--- FINAL REPLY AGENT: Crafting response ---")
    
    # 1. Check for FAQ context in system messages
    faq_context = None
    for msg in state.get("messages", []):
        content = msg.content if hasattr(msg, 'content') else msg.get('content', '')
        if content.startswith("FAQ_CONTEXT:"):
            faq_context = content.replace("FAQ_CONTEXT:", "").strip()
            break
    
    # 2. Extract other data
    order_id = state.get("order_id", "Unknown")
    extracted = state.get("extracted_entities", {})
    refund_status = state.get("refund_status", "")
    
    # 3. Build context and prompt
    if faq_context:
        # FAQ path
        context = f"Policy Answer: {faq_context}"
        prompt = f"""
        You are a polite customer support agent.
        Use the policy answer below to respond directly to the user.
        Keep it concise and friendly.
        
        POLICY ANSWER: {faq_context}
        """
    else:
        # Order/Refund path
        context = f"""
        Order ID: {order_id}
        Status: {extracted.get('status', 'N/A')}
        Estimated Delivery: {extracted.get('estimated_delivery', 'N/A')}
        Refund Status: {refund_status}
        Error: {extracted.get('error', 'None')}
        """
        # Build the prompt based on data
        prompt = f"""
        You are a polite customer support agent.
        Based on this data, write a friendly 2-3 sentence response to the user.
        
        {context}
        
        RULES:
        - If refund_status is 'approved', say "Your refund has been approved!"
        - If refund_status is 'denied_past_window', say "I'm sorry, but your order is outside the 30-day window."
        - If there's an error, apologize and ask for the order number.
        - If order status is 'Shipped', tell them the delivery date.
        - Be empathetic and concise.
        """
    
    print(f"📋 Context:\n{context}")
    logger.info(f"Final reply prompt: {prompt}")
    
    # 4. Invoke the LLM (now prompt is guaranteed to be defined)
    response = llm.invoke(prompt)
    logger.info("Exiting Final_Reply_Agent")
    
    return {"messages": [{"role": "assistant", "content": response.content}]}