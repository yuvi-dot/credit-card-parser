import json
from utils.pdf_reader import extract_text
from detector import detect_issuer

from parsers.hdfc import HDFCParser
from parsers.icici import ICICIParser
from parsers.amex import AmexParser
from parsers.chase import ChaseParser
from parsers.wells_fargo import WellsFargoParser

PARSER_MAP = {
    "HDFC": HDFCParser,
    "ICICI": ICICIParser,
    "AMEX": AmexParser,
    "CHASE": ChaseParser,
    "WELLS_FARGO": WellsFargoParser
}

def main(pdf_path):
    text = extract_text(pdf_path)
    from utils.normalizer import clean_text
    text = clean_text(text)
    issuer = detect_issuer(text)
    parser = PARSER_MAP[issuer](text)
    data = parser.parse()

    with open("output/result.json", "w") as f:
        json.dump(data, f, indent=4)

    print(json.dumps(data, indent=4))

if __name__ == "__main__":
    import sys
    main(sys.argv[1])
