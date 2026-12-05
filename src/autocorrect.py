
import re
from spellchecker import SpellChecker

# Initialize spelling checker
spell = SpellChecker()


def correct_word(word):
    """Correct a word while preserving its capitalization."""

    corrected = spell.correction(word.lower())

    if corrected is None:
        return word

    if word.isupper():
        return corrected.upper()

    if word.istitle():
        return corrected.capitalize()

    return corrected


def get_corrections(text):
    """Return details of all spelling corrections."""

    corrections = []

    def replace_word(match):
        original = match.group(0)
        corrected = correct_word(original)

        if original.lower() != corrected.lower():
            corrections.append({
                "Original Word": original,
                "Corrected Word": corrected
            })

        return corrected

    re.sub(r"[A-Za-z]+(?:'[A-Za-z]+)?", replace_word, text)

    return corrections


def correct_text(text):
    """Correct spelling while preserving punctuation."""

    return re.sub(
        r"[A-Za-z]+(?:'[A-Za-z]+)?",
        lambda match: correct_word(match.group(0)),
        text
    )


if __name__ == "__main__":

    print("=" * 45)
    print("       SMART AUTOCORRECT ENGINE")
    print("=" * 45)

    text = input("\nEnter a sentence: ")

    corrected = correct_text(text)
    corrections = get_corrections(text)

    print("\nOriginal Text:")
    print(text)

    print("\nCorrected Text:")
    print(corrected)

    print("\nCorrection History:")

    if corrections:
        for item in corrections:
            print(
                item["Original Word"],
                "->",
                item["Corrected Word"]
            )
    else:
        print("No corrections required.")

    print("=" * 45)
