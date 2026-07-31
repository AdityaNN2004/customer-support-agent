# test_faq_tool.py
from src.tools.search_tools import query_knowledge_base

if __name__ == "__main__":
    # Test the exact query you ran in MySQL
    test_question = "return policy for damaged items"
    answer = query_knowledge_base(test_question)
    
    print(f"Question: {test_question}")
    print(f"Answer: {answer}")