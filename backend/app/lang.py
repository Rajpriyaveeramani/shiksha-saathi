import re

TANGLISH = {"evlo", "evvalavu", "epdi", "eppadi", "enna", "venum",
            "panna", "pannunga", "irukku", "illa", "eppo", "enga", "kattanum"}
HINGLISH = {"kya", "kaise", "kitna", "kitni", "hai", "karna",
            "kab", "kahan", "mujhe", "chahiye", "nahi"}

def detect_lang(text: str) -> str:
    if re.search(r"[\u0B80-\u0BFF]", text): return "Tamil"
    if re.search(r"[\u0C00-\u0C7F]", text): return "Telugu"
    if re.search(r"[\u0D00-\u0D7F]", text): return "Malayalam"
    if re.search(r"[\u0900-\u097F]", text): return "Hindi"
    words = set(re.findall(r"[a-z]+", text.lower()))
    if len(words & TANGLISH) >= 2: return "Tanglish (Tamil in English letters)"
    if len(words & HINGLISH) >= 2: return "Hinglish (Hindi in English letters)"
    return "English"