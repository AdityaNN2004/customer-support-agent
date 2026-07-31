# src/agents/triage.py
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Literal
from src.utils.logger import logger

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class TriageDecision(BaseModel):
    reasoning: str = Field(description="Brief explanation for why this routing path was selected.")
    next_agent: Literal["faq", "order", "refund"] = Field(
        description="The specialized agent node that must handle this specific request."
    )

llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=GROQ_API_KEY)
structured_llm = llm.with_structured_output(TriageDecision)

def get_message_content(msg):
    """Extract content from either a dict or a message object."""
    if hasattr(msg, 'content'):
        return msg.content
    elif isinstance(msg, dict):
        return msg.get('content', '')
    return ''

def triage_agent(state):
    logger.info("Triage: classifying query...")
    print("--- TRIAGE AGENT: Classifying Intent ---")
    
    messages = state.get("messages", [])
    if not messages:
        return {"next_agent": "faq"}

    # Extract content safely
    last_user_message = get_message_content(messages[-1])
    print(f"📝 Query to classify: {last_user_message}")

    system_prompt = (
        "You are a strict triage router for a customer support system.\n"
        "You MUST classify every query into exactly ONE of these three categories:\n\n"
        "1. 'faq' - Use for ANY policy, rule, or general information question.\n"
        "   Examples:\n"
        "   - 'What is your return policy?'\n"
        "   - 'Can I return a damaged item?'\n"
        "   - 'How long does shipping take?'\n"
        "   - 'Do you accept returns?'\n"
        "   - 'What is your refund policy?'\n"
        "   - 'How do I track my order?'\n\n"
        "2. 'order' - Use when the user explicitly asks about a specific order's status.\n"
        "   Examples:\n"
        "   - 'Where is my order #123?'\n"
        "   - 'Has my order shipped?'\n"
        "   - 'What is the status of order ORD-10002?'\n"
        "   - 'I haven't received my package yet.'\n\n"
        "3. 'refund' - Use ONLY when the user explicitly says they want MONEY BACK.\n"
        "   Examples:\n"
        "   - 'I want my money back for order #123.'\n"
        "   - 'Please refund order ORD-10002.'\n"
        "   - 'I demand a refund.'\n"
        "   - 'I want reimbursement for order #123.'\n\n"
        "CRITICAL RULES:\n"
        "- If the user asks about a policy (like 'Can I return X?' or 'What is the return policy?'), ALWAYS choose 'faq'.\n"
        "- If the user explicitly requests MONEY BACK for a specific order, choose 'refund'.\n"
        "- If they ask about shipping or tracking, choose 'order'.\n"
        "- DO NOT choose 'refund' for policy questions. Choose 'faq'.\n"
        "- DO NOT choose 'refund' unless they explicitly say 'refund', 'money back', or 'reimbursement'."
    )

    decision = structured_llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": last_user_message}
    ])

    print(f"✅ Decision: Route to -> {decision.next_agent.upper()}")
    print(f"💡 Reasoning: {decision.reasoning}")

    return {"next_agent": decision.next_agent}