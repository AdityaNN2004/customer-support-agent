# src/test/test_triage.py
from src.agents.triage import triage_agent

test_queries = [
    "Where is my order #ORD-10002?",
    "I want my money back for order #ORD-10001",
    "Please refund order #ORD-10002",
    "What is your return policy for damaged items?",
    "Can I return the lunch bag from order #ORD-10003?",
    "How long does shipping take?",
    "I haven't received my package yet.",
]

print("=" * 60)
print("TESTING TRIAGE CLASSIFICATION")
print("=" * 60)

for query in test_queries:
    print(f"\n📝 Testing: '{query}'")
    result = triage_agent({"messages": [{"role": "user", "content": query}]})
    print(f"🏷️  Result: {result['next_agent'].upper()}")
    print("-" * 40)