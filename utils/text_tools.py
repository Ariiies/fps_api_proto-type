import re

# pre-compile patterns to clean
RE_WHITESPACE = re.compile(r'\s+')
RE_COLONS = re.compile(r'\s*:\s*') 


#  internal helper function to clean text
def clean_text(text: str) -> str:
    """
    Internal helper: Clean and normalize text.
    """
    if not text: return ""  # returning empty string is better than None for strict type hinting
    
    # normalize whitespace and colons 
    norm_text = RE_COLONS.sub(': ', RE_WHITESPACE.sub(' ', text)).strip()
    # optional: in the future, add more cleaning steps here (e.g., remove special characters, etc.)
    # ej: norm_text = re.sub(r'[^\w\s:]', '', norm_text)  # remove special characters except colons
    
    return norm_text

