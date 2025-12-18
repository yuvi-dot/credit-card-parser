from utils.pdf_reader import extract_text
from utils.normalizer import clean_text
import sys
import re

def debug_pdf(pdf_path):
    print(f"--- Debugging {pdf_path} ---")
    raw = extract_text(pdf_path)
    cleaned = clean_text(raw)
    
    print("--- Cleaned Text Start ---")
    print(cleaned[:1000])
    print("--- Cleaned Text End ---")
    
    if "amex" in pdf_path.lower():
        print("Checking Amex patterns...")
        m = re.search(r"Membership Number", cleaned, re.IGNORECASE)
        print(f"Found 'Membership Number': {m}")
        m = re.search(r"XXXXXX-(\d{5})", cleaned)
        print(f"Found Masked Card: {m}")
        
    if "hdfc" in pdf_path.lower():
        print("Checking HDFC patterns...")
        # Test stricter regex
        m = re.search(r"Total Dues.*?([\d,]+\.\d{2})", cleaned, re.IGNORECASE | re.DOTALL)
        print(f"Found Total Dues (strict): {m.groups() if m else 'None'}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for path in sys.argv[1:]:
            debug_pdf(path)
