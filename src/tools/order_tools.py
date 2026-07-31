from langchain_core.tools import tool
from src.utils.logger import logger
import pymysql
from src.config import get_db_connection  

# src/tools/order_tools.py
import pymysql
from src.config import Config

def fetch_order_details(order_number: str) -> dict:
    logger.info(f"In - fetch_order_details tool for order: {order_number}")
    print(f"🔎 Querying DB for order: {order_number}")
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            # Use parameterized query to prevent SQL injection
            sql = """
                SELECT o.order_number, o.shipping_status, o.estimated_delivery, 
                       o.purchase_date, oi.product_name, oi.quantity, oi.return_eligible
                FROM orders o
                LEFT JOIN order_items oi ON o.id = oi.order_id
                WHERE o.order_number = %s
            """
            cursor.execute(sql, (order_number,))
            rows = cursor.fetchall()
            
            print(f"📦 Raw DB result: {rows}")
            
            if not rows:
                print(f"❌ No rows found for {order_number}")
                return {"error": f"Order {order_number} not found."}
            
            result = {
                "status": rows[0]["shipping_status"],
                "estimated_delivery": str(rows[0]["estimated_delivery"]),
                "purchase_date": str(rows[0]["purchase_date"]),
                "items": [
                    {
                        "name": r["product_name"],
                        "qty": r["quantity"],
                        "return_eligible": r["return_eligible"]
                    }
                    for r in rows if r["product_name"] is not None
                ]
            }
            print(f"✅ Tool returning: {result}")
            return result
    except Exception as e:
        print(f"⚠️ DB Error: {e}")
        return {"error": str(e)}
    finally:
        logger.info("Out - fetch_order_details tool")
        connection.close()