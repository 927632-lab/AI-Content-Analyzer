
import re
from collections import Counter


STOPWORDS = {
    "de", "la", "el", "y", "en", "que", "los", "las",
    "un", "una", "es", "por", "con", "para", "del",
    "se", "no", "como", "al", "lo", "su", "sus",
    "más", "pero", "muy", "ya", "o", "a", "the",
    "and", "is", "in", "of", "to", "it", "for",
    "on", "with", "this", "that", "are", "was"
}


def analyze_text(text):
    words = re.findall(
        r"\b[a-záéíóúñüA-ZÁÉÍÓÚÑÜ]+\b",
        text.lower()
    )

    keywords = Counter(
        word for word in words
        if word not in STOPWORDS and len(word) > 3
    )

    sentences = [
        sentence.strip()
        for sentence in re.split(r"[.!?]+", text)
        if sentence.strip()
    ]

    return {
        "total_words": len(words),
        "unique_words": len(set(words)),
        "total_sentences": len(sentences),
        "average_word_length": (
            round(sum(map(len, words)) / len(words), 2)
            if words else 0
        ),
        "keywords": keywords.most_common(10)
    }
