from src.tools.order_tools import fetch_order_details

if __name__ == "__main__":
    # Test an order from your seed data
    result = fetch_order_details("ORD-10003")
    print("Order Result:", result)