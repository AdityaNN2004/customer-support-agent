from langchain_core.tools import tool
import os
# from langchain_tavily import TavilySearch
# TAVILY_API_KEY =os.getenv("TAVILY_API_KEY")
# tavily_tool = TavilySearch(max_result=5)
from src.config import get_db_connection

# src/tools/search_tools.py
import pymysql
from src.config import Config
from src.utils.order_utils import extract_order_id
from src.utils.logger import logger

def query_knowledge_base(user_question: str) -> str:
    logger.info("In - query_knowledge_base tool")
    """Return policy answer, optionally incorporating item-specific info."""
    # First, check if an order ID is mentioned
    order_id = extract_order_id(user_question)
    item_name = None
    if order_id:
        # Try to extract a product name from the question (simplistic)
        # In a real app, use NER or an LLM to extract product names.
        # For now, we'll do a basic keyword search.
        keywords = ["lunch bag", "t-shirt", "shorts", "water bottle"]
        for kw in keywords:
            if kw.lower() in user_question.lower():
                item_name = kw
                break

    # Query the general policy
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            sql = """
                SELECT answer,
                       MATCH(question, answer) AGAINST(%s) AS relevance
                FROM faq_knowledge
                WHERE MATCH(question, answer) AGAINST(%s)
                ORDER BY relevance DESC
                LIMIT 1
            """
            cursor.execute(sql, (user_question, user_question))
            result = cursor.fetchone()
            policy_answer = result["answer"] if result else "No specific policy found."

            # If we have an order ID and item name, check return_eligible
            if order_id and item_name:
                item_sql = """
                    SELECT return_eligible
                    FROM order_items oi
                    JOIN orders o ON oi.order_id = o.id
                    WHERE o.order_number = %s
                      AND LOWER(oi.product_name) LIKE %s
                """
                cursor.execute(item_sql, (order_id, f"%{item_name}%"))
                item_result = cursor.fetchone()
                if item_result:
                    if item_result["return_eligible"]:
                        policy_answer += " Additionally, this specific item is eligible for return according to our records."
                    else:
                        policy_answer += " However, please note that this specific item is marked as non-returnable. Contact support for further assistance."
            return policy_answer
    finally:
        logger.info("Out - query_knowledge_base tool")
        connection.close()