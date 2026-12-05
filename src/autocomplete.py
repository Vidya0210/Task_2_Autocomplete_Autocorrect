
from collections import defaultdict, Counter
import re


# -----------------------------------------
# TRAINING DATA
# -----------------------------------------

training_sentences = [
    "i love machine learning",
    "i love machine intelligence",
    "i love machine technology",
    "i love learning python",
    "i love artificial intelligence",
    "machine learning is amazing",
    "machine learning is useful",
    "machine learning helps computers learn",
    "artificial intelligence is changing technology",
    "artificial intelligence helps people",
    "python is a programming language",
    "python is useful for data science",
    "data science uses machine learning",
    "data science is interesting",
    "i am learning python",
    "i am learning data science",
    "i enjoy learning new technology",
    "deep learning is part of machine learning",
    "technology makes life easier",
    "computers can learn from data",
    "natural language processing is interesting",
    "i love artificial intelligence",
    "i love data science",
    "i enjoy machine learning",
    "python helps in data analysis",
    "data analysis helps businesses",
    "machine learning predicts future results",
    "python programming is interesting",
    "python programming helps developers",
    "data science uses python",
    "artificial intelligence uses data",
    "deep learning uses neural networks"
]


# -----------------------------------------
# MODEL STORAGE
# -----------------------------------------

bigram_model = defaultdict(Counter)
trigram_model = defaultdict(Counter)


# -----------------------------------------
# MODEL TRAINING
# -----------------------------------------

def train_model(sentences):

    bigram_model.clear()
    trigram_model.clear()

    for sentence in sentences:

        words = re.findall(r"\b[a-z]+\b", sentence.lower())

        # Bigram model
        for i in range(len(words) - 1):

            previous_word = words[i]
            next_word = words[i + 1]

            bigram_model[previous_word][next_word] += 1

        # Trigram model
        for i in range(len(words) - 2):

            context = tuple(words[i:i + 2])
            next_word = words[i + 2]

            trigram_model[context][next_word] += 1


# -----------------------------------------
# NEXT WORD PREDICTION
# -----------------------------------------

def predict_next_word(text, limit=5):

    words = re.findall(r"\b[a-z]+\b", text.lower())

    if not words:
        return []

    predictions = Counter()
    model_used = "Bigram"

    # Try trigram first
    if len(words) >= 2:

        context = tuple(words[-2:])

        if context in trigram_model:

            predictions = trigram_model[context]
            model_used = "Trigram"

    # Fallback to bigram
    if not predictions:

        last_word = words[-1]
        predictions = bigram_model.get(last_word, Counter())
        model_used = "Bigram"

    if not predictions:
        return []

    total = sum(predictions.values())

    results = []

    for word, frequency in predictions.most_common(limit):

        confidence = (frequency / total) * 100

        results.append({
            "word": word,
            "frequency": frequency,
            "confidence": round(confidence, 2),
            "model": model_used
        })

    return results


# -----------------------------------------
# TRAIN MODEL
# -----------------------------------------

train_model(training_sentences)


# -----------------------------------------
# TEST PROGRAM
# -----------------------------------------

if __name__ == "__main__":

    print("=" * 45)
    print("       SMART AUTOCOMPLETE ENGINE")
    print("=" * 45)

    text = input("\nEnter a sentence: ")

    suggestions = predict_next_word(text)

    print("\nNext Word Suggestions:")

    if suggestions:

        for index, item in enumerate(suggestions, start=1):

            print(
                f"{index}. {item['word']} | "
                f"Frequency: {item['frequency']} | "
                f"Confidence: {item['confidence']}% | "
                f"Model: {item['model']}"
            )

    else:
        print("No suggestions found.")

    print("=" * 45)
