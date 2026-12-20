import sys
import re
from typing import Tuple

def compute_productivity_index(text: str) -> Tuple[int, str]:
    """
    Compute Productivity Index and generate rewritten text.
    Rules:
    - Score = (100 - 0.5 × avg_sentence_length) + (2 × punctuation_density) - (1 × capitalization_frequency)
    - Rewrite: remove redundant words, max 3 sentences, final sentence ends with exclamation
    """
    if not text or not text.strip():
        return 0, ""

    # Split into sentences
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    if not sentences:
        return 0, ""

    # Compute average sentence length (words)
    total_words = sum(len(re.findall(r\b\w+\b', s)) for s in sentences)
    avg_sentence_length = total_words / len(sentences)

    # Compute punctuation density (count of .!? per character)
    punctuation_count = sum(s.count(c) for c in '.!?') for s in sentences)
    total_chars = sum(len(s) for s in sentences)
    punctuation_density = punctuation_count / total_chars if total_chars > 0 else 0

    # Capitalization frequency (number of sentences starting with capital)
    capitalization_count = sum(1 for s in sentences if s and s[0].isupper())
    capitalization_frequency = capitalization_count / len(sentences) if len(sentences) > 0 else 0

    # Compute score
    score = 100 - 0.5 * avg_sentence_length + 2 * punctuation_density - capitalization_frequency
    score = max(0, min(100, round(score)))  # Clamp between 0 and 100

    # Rewrite logic
    rewritten = rewrite_text(sentences, score)

    return score, rewritten


def rewrite_text(sentences: list, score: int) -> str:
    """
    Rewrite text based on score:
    - If score ≥ 60: return original (no rewrite)
    - If score < 60: condense to max 3 sentences, final ends with exclamation
    """
    if score >= 60:
        return ' '.join(sentences).strip()

    # Rewrite: reduce redundancy, simplify, max 3 sentences
    rewritten_sentences = []
    for i, sentence in enumerate(sentences):
        if i >= 3:
            break
        # Remove redundant words (e.g., 'very', 'a lot', 'many', 'quite', 'so', 'extremely')
        cleaned = re.sub(r'\b(very|a lot|many|quite|so|extremely)\b', '', sentence, flags=re.IGNORECASE)
        # Trim excess
        cleaned = re.sub(r'\b(\s+|\s+and\s+|\s+but\s+|\s+or\s+)\b', ' ', cleaned)
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        if cleaned:
            rewritten_sentences.append(cleaned)
    
    # Final sentence must end with exclamation
    if rewritten_sentences:
        final = rewritten_sentences[-1]
        if not final.endswith('!'):
            final = final + '!'  # Only add exclamation if not already present
        rewritten_sentences[-1] = final
    
    # Join with proper spacing
    result = ' '.join(rewritten_sentences)
    return result.strip()


def main():
    """
    CLI entry point.
    Accepts input text, computes score, outputs score and rewritten text.
    """
    if len(sys.argv) < 2:
        print("Usage: python main.py <text>")
        sys.exit(1)

    text = ' '.join(sys.argv[1:])
    score, rewritten = compute_productivity_index(text)
    print(f"Score: {score} | Rewritten: {rewritten}")

if __name__ == "__main__":
    main()