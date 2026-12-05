
import re
from collections import Counter


def analyze_text(text):
    """Analyze text and return useful statistics."""

    # Extract words
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    # Extract sentences
    sentences = re.findall(r"[^.!?]+", text)

    # Count words
    total_words = len(words)

    # Count unique words
    unique_words = len(set(words))

    # Count sentences
    total_sentences = len([
        sentence for sentence in sentences
        if sentence.strip()
    ])

    # Calculate average word length
    average_word_length = (
        sum(len(word) for word in words) / total_words
        if total_words > 0 else 0
    )

    # Find most common words
    common_words = Counter(words).most_common(10)

    return {
        "total_words": total_words,
        "unique_words": unique_words,
        "total_sentences": total_sentences,
        "average_word_length": round(average_word_length, 2),
        "common_words": common_words
    }


if __name__ == "__main__":

    print("=" * 45)
    print("          TEXT ANALYSIS MODULE")
    print("=" * 45)

    text = input("\nEnter text for analysis: ")

    result = analyze_text(text)

    print("\nTEXT ANALYSIS RESULTS")
    print("-" * 45)

    print("Total Words:", result["total_words"])
    print("Unique Words:", result["unique_words"])
    print("Total Sentences:", result["total_sentences"])
    print("Average Word Length:", result["average_word_length"])

    print("\nTOP 10 MOST COMMON WORDS")

    for word, count in result["common_words"]:
        print(f"{word}: {count}")

    print("=" * 45)
