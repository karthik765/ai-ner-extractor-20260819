"""Rule-based named entity recognition."""
import re
from collections import defaultdict

GAZ = {
    "PERSON": {"alice", "bob", "carol", "dave", "erin", "frank"},
    "ORG": {"acme corp", "globex", "initech", "umbrella"},
    "LOC": {"paris", "london", "tokyo", "new york", "berlin"},
}

PATTERNS = [
    ("DATE", r"\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* \d{1,2}(?:st|nd|rd|th)?\b"),
    ("MONEY", r"\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?"),
]

def extract(text: str):
    found = defaultdict(list)
    lower = text.lower()
    for label, words in GAZ.items():
        for w in words:
            for m in re.finditer(r"\b" + re.escape(w) + r"\b", lower):
                found[label].append((m.start(), w))
    for label, pat in PATTERNS:
        for m in re.finditer(pat, text):
            found[label].append((m.start(), m.group(0)))
    for label in found:
        found[label].sort()
    return found
