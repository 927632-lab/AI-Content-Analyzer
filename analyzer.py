
import re
from collections import Counter

def analyze_text(text):
    words = re.findall(
        r'\b[a-záéíóúñü]+\b',
        text.lower()
    )

    common_words = {
        "de", "la", "el", "y", "en", "que",
        "los", "las", "un", "una", "es", "por",
        "con", "para", "del", "se"
    }

    keywords = Counter(
        word for word in words
        if word not in common_words and len(word) > 3
    )

    return {
        "total_words": len(words),
        "unique_words": len(set(words)),
        "keywords": keywords.most_common(10)
    }

if __name__ == "__main__":
    text = input("Enter your text: ")

    result = analyze_text(text)

    print("\n--- AI CONTENT ANALYZER ---")
    print("Total words:", result["total_words"])
    print("Unique words:", result["unique_words"])
    print("Top keywords:", result["keywords"])
