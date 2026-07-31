# src/utils/order_utils.py
import re

def extract_order_id(text: str) -> str | None:
    """Extract order number from text supporting multiple formats."""
    # List of patterns to try
    patterns = [
        r'(ORD-\d{5})',          # ORD-12345
        r'#(\d{5,})',            # #12345 (capture digits)
        r'order\s*#?\s*(\d{5,})', # order #12345 or order 12345
        r'(ORD\d{5})',           # ORD12345
    ]
    for pat in patterns:
        match = re.search(pat, text, re.IGNORECASE)
        if match:
            # If pattern has a capture group, use that; else use whole match
            return match.group(1) if match.lastindex else match.group(0)
    return None