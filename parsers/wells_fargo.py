import re
from parsers.base import BaseParser

class WellsFargoParser(BaseParser):
    def parse(self):
        return {
            "issuer": "Wells Fargo",
            "card_last_4": re.search(r"Ending in (\d{4})", self.text).group(1),
            "payment_due_date": re.search(r"Payment Due Date\s+(\d{2}/\d{2}/\d{4})", self.text).group(1),
            "minimum_amount_due": re.search(r"Minimum Payment\s+\$(\d+\.\d{2})", self.text, re.IGNORECASE | re.DOTALL).group(1),
            "total_amount_due": re.search(r"New Balance\s+\$(\d+\.\d{2})", self.text).group(1)
        }
