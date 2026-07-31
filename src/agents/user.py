from langchain.agents import create_agent
from src.models import llm
import re
from pydantic import BaseModel, Field
from typing import Literal
# from src.state import AgentState
from src.utils.logger import logger
def user_agent(state):
    logger.info("Entered in User_Agent")
    last_message = state["messages"][-1]
    raw_text = last_message.content
    masked_text = re.sub(r'\b(?:\d:{4}[- ]?){3}\d{4}\b','[REDACTED-CREDIT-CARD]',raw_text)
    clean_text = " ".join(masked_text.split())
    logger.info("Exited User_Agent")
    return{
        "messages": [{"role": "user", "content": clean_text}] 
    }