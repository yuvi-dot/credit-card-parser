import re
from parsers.base import BaseParser

class ICICIParser(BaseParser):
    def parse(self):
        return {
            "issuer": "ICICI Bank",
            "card_last_4": re.search(r"XXXX(\d{4})", self.text, re.IGNORECASE).group(1),
            "payment_due_date": re.search(r"PAYMENT DUE DATE\s*[:\-]?\s*(.+?)(?:\n|$)", self.text, re.IGNORECASE).group(1).strip(),
            "minimum_amount_due": re.search(r"Minimum Amount Due.*?([\d,]+\.\d{2})", self.text, re.IGNORECASE | re.DOTALL).group(1),
            "total_amount_due": re.search(r"Total Amount due.*?([\d,]+\.\d{2})", self.text, re.IGNORECASE | re.DOTALL).group(1)
        }
