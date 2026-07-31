from src.tools.search_tools import query_knowledge_base

from src.utils.logger import logger

def faq_agent(state):
    logger.info("Entered in Faq_Agent")
    print("--- FAQ AGENT: Searching knowledge base ---")
    
    last_message = state["messages"][-1]
    query = last_message.content if hasattr(last_message, 'content') else last_message.get('content', '')
    
    print(f"📝 FAQ Query: {query}")
    
    # Call the database tool
    answer = query_knowledge_base(query)
    
    print(f"📚 FAQ Answer: {answer}")
    logger.info("Exited from Faq_Agent")
    # IMPORTANT: Append the answer as a system message so final reply can see it
    return {
        "messages": [{"role": "system", "content": f"FAQ_CONTEXT: {answer}"}]
    }