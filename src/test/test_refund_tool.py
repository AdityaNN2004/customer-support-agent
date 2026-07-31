# src/test/test_refund_tool.py
from src.tools.refund_tools import check_order_age, process_refund

if __name__ == "__main__":
    print("Testing Refund Tools...")
    
    # Test ORD-10001 (45 days old → should be False)
    print("\n🔍 Checking ORD-10001 (should be denied):")
    result = check_order_age("ORD-10001")
    print(f"Eligible? {result}")
    
    # Test ORD-10002 (5 days old → should be True)
    print("\n🔍 Checking ORD-10002 (should be approved):")
    result = check_order_age("ORD-10002")
    print(f"Eligible? {result}")
    
    # Test processing refund for ORD-10002
    print("\n💸 Processing refund for ORD-10002:")
    success = process_refund("ORD-10002")
    print(f"Success? {success}")