"""Demo: extract entities from a sample sentence."""
from ner import extract

if __name__ == "__main__":
    text = ("Alice from Acme Corp met Bob in Paris on dec 15 and they signed "
            "a $1,250,000.50 deal with Globex.")
    for label, ents in extract(text).items():
        print(f"{label:6}", ", ".join(w for _, w in ents))
