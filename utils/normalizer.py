
def clean_text(text: str) -> str:
    """
    Cleans extracted text by fixing common corruption patterns like double characters.
    Example: 'HHUUMMAANN RRIIGGHHTTSS' -> 'HUMAN RIGHTS'
    """
    if not text:
        return ""

    lines = text.split('\n')
    cleaned_lines = []

    for line in lines:
        cleaned_lines.append(normalize_line(line))
    
    return '\n'.join(cleaned_lines)


def normalize_line(line: str) -> str:
    """
    Analyzes a line to check for 'double character' corruption and fixes it if detected.
    Heuristic: If > 40% of characters are identical to the next character, assume corruption.
    """
    if not line or len(line) < 4:
        return line

    # Calculate repetition ratio
    matches = 0
    total_pairs = len(line) - 1
    
    if total_pairs == 0:
        return line

    for i in range(total_pairs):
        if line[i] == line[i+1]:
            matches += 1
    
    ratio = matches / total_pairs
    
    # Threshold 0.40 handles pure doubling (0.50) while avoiding false positives like "bookkeeping" (~0.30)
    if ratio > 0.40:
        # It's likely doubled. We reconstruct by taking every 2nd character.
        # But we must be careful: string might be "HHeelllloo".
        # A simple "replace aa with a" might fail on "book" -> "bok" if we just applied regex globally.
        # However, since we detected the whole line is bad, we can try to "deduplicate" intelligently.
        # If perfect doubling (AABBCC), we can just take every even index?
        # Let's try to verify if it is semi-perfect doubling.
        
        # Strategy: Use regex replacement for (char)\1 -> \char
        # Since we've decided the line is corrupted, we accept the risk of changing "good" double letters 
        # (which shouldn't exist much in a line that is >40% repetition unless the whole line IS doubled).
        import re
        # This replaces any character followed by itself with the single character
        return re.sub(r'(.)\1', r'\1', line)
    
    return line
