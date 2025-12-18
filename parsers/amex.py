import re
from parsers.base import BaseParser

class AmexParser(BaseParser):
    def parse(self):
        # Amex might use "Closing Balance" or "New Balance"
        return {
            "issuer": "American Express",
            "card_last_4": re.search(r"XXXXXX-(\d{5})", self.text).group(1)[-4:],
            "payment_due_date": re.search(r"(?:Due by|Payment Due Date).*?([A-Za-z]+\s*\d{1,2},?\s*20\d{2})", self.text, re.IGNORECASE | re.DOTALL).group(1),
            "minimum_amount_due": re.search(r"(?:Minimum\s+Payment|Min\s+Payment\s+Due).*?([\d,]+\.\d{2})", self.text, re.IGNORECASE | re.DOTALL).group(1),
            "total_amount_due": re.search(r"Closing Balance.*?([\d,]+\.\d{2})", self.text, re.IGNORECASE | re.DOTALL).group(1)
        }
