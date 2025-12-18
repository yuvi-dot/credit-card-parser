import re
from parsers.base import BaseParser

class ChaseParser(BaseParser):
    def parse(self):
        return {
            "issuer": "Chase Bank",
            "card_last_4": re.search(r"\*{4} (\d{4})", self.text).group(1),
            "payment_due_date": "Not explicitly mentioned",
            "minimum_amount_due": re.search(r"Minimum Payment Due.*?\$(\d+\.\d{2})", self.text, re.IGNORECASE | re.DOTALL).group(1),
            "total_amount_due": re.search(r"Ending Balance:\$(\d+\.\d{2})", self.text).group(1)
        }
