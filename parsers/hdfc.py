import re
from parsers.base import BaseParser

class HDFCParser(BaseParser):
    def parse(self):
        # Clean text might have removed some separators or newlines might separate keys and values
        # We use DOTALL and optional separators
        return {
            "issuer": "HDFC Bank",
            "card_last_4": re.search(r"(?:Card No|Card Number).*?(\d{4})(?:\D|$)", self.text, re.IGNORECASE | re.DOTALL).group(1),
            "payment_due_date": re.search(r"Payment Due Date.*?(\d{2}[/-]?\d{2}[/-]?\d{4})", self.text, re.IGNORECASE | re.DOTALL).group(1),
            "minimum_amount_due": re.search(r"Min(?:imum)? Amount Due.*?([\d,]+\.\d{2})", self.text, re.IGNORECASE | re.DOTALL).group(1),
            "total_amount_due": re.search(r"Total Dues.*?([\d,]+\.\d{2})", self.text, re.IGNORECASE | re.DOTALL).group(1)
        }
