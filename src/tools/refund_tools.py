from langchain_core.tools import tool
from src.config import get_db_connection

# src/tools/refund_tools.py
import pymysql
from src.config import Config
from src.utils.logger import logger


def check_order_age(order_number: str) -> bool:
    logger.info(f"In - check_order_age tool for order: {order_number}")
    print(f"🔎 Checking age for order: {order_number}")
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            sql = """
                SELECT DATEDIFF(NOW(), purchase_date) AS days_since
                FROM orders 
                WHERE order_number = %s
            """
            cursor.execute(sql, (order_number,))
            result = cursor.fetchone()
            
            if not result:
                print(f"❌ Order {order_number} not found in DB.")
                return False
            
            days_since = result["days_since"]
            print(f"📅 Order is {days_since} days old.")
            is_eligible = days_since <= 30
            print(f"✅ Eligible? {is_eligible}")
            return is_eligible
    finally:
        logger.info("Out - check_order_age tool")
        connection.close()

def process_refund(order_number: str) -> bool:
    """
    Inserts a 'Pending' refund record into the refunds table.
    Returns True if successful, False otherwise.
    """
    logger.info(f"In - process_refund tool for order: {order_number}")
    print(f"💸 Processing refund for order: {order_number}")
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            # First, check if a pending/approved refund already exists
            check_sql = """
                SELECT id FROM refunds 
                WHERE order_id = (SELECT id FROM orders WHERE order_number = %s)
                AND status IN ('Pending', 'Approved')
            """
            cursor.execute(check_sql, (order_number,))
            if cursor.fetchone():
                print(f"⚠️ Refund already pending for {order_number}")
                return False  # <-- MUST RETURN FALSE
            
            # Insert new refund record
            sql = """
                INSERT INTO refunds (order_id, status, processed_at)
                SELECT id, 'Pending', NOW() 
                FROM orders 
                WHERE order_number = %s
            """
            affected_rows = cursor.execute(sql, (order_number,))
            connection.commit()
            
            if affected_rows > 0:
                print(f"✅ Refund processed successfully for {order_number}")
                return True   # <-- MUST RETURN TRUE
            else:
                print(f"❌ Order {order_number} not found for refund.")
                return False  # <-- MUST RETURN FALSE
    finally:
        logger.info("Out - process_refund tool")
        connection.close()