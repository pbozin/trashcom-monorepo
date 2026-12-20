import re
import sys


def compute_productivity_index(text: str) -> float:
    """
    Compute the Productivity Index based on:
    - Average sentence length (penalized)
    - Punctuation density (rewarded)
    - Capitalization frequency (penalized)
    """
    if not text or not text.strip():
        return 0.0

    # Split into sentences
    sentences = re.split(r'\s*([.!?])\s*', text)
    # Filter out empty strings and keep only actual sentences
    sentences = [s for s in sentences if s.strip()]
    
    # Extract actual sentence content (without delimiters)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    
    if not sentence_contents:
        return 0.0

    # Compute average sentence length
    avg_sentence_length = sum(len(s) for s in sentence_contents) / len(sentence_contents)

    # Compute punctuation density
    punctuation_count = sum(s.count(c) for c in '.!?') for s in sentence_contents)
    punctuation_density = punctuation_count / len(sentence_contents) if len(sentence_contents) > 0 else 0

    # Compute capitalization frequency
    capitalization_count = sum(s.count(c) for s in sentence_contents for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    capitalization_frequency = capitalization_count / len(sentence_contents) if len(sentence_contents) > 0 else 0

    # Score formula: (100 - 0.5×avg_sentence_length) + (2×punctuation_density) - (1×capitalization_frequency)
    score = (100 - 0.5 * avg_sentence_length) + (2 * punctuation_density) - (1 * capitalization_frequency)
    
    return min(max(score, 0.0), 100.0)


def rewrite_text(sentences: list[str]) -> str:
    """
    Rewrite text to:
    - Remove redundant words
    - Max 3 sentences
    - Final sentence ends with exclamation
    """
    if not sentences or not any(sentences):
        return "This is done."

    # Condense sentences to max 3
    rewritten_sentences = []
    for i, sentence in enumerate(sentences):
        if i >= 3:
            break
        # Remove redundant words (e.g., 'very', 'a', 'the', 'is', 'was')
        # Simplify to core ideas
        simplified = re.sub(r'\b(very|a|the|is|was|and|but|or|so|because|for|with|of|in|on|at|by|from|up|down|out|into|through|between|among|over|under|around|beside|near|far|between|within|above|below|except|except|despite|even|still|yet|however|therefore|thus|meanwhile|while|since|until|after|before|during|as|when|because|since|while|during|after|before|during|as|when)\b', '', sentence, flags=re.IGNORECASE)
        # Trim and ensure no trailing punctuation
        simplified = re.sub(r'[.!?]+$', '', simplified)
        simplified = simplified.strip()
        if simplified:
            rewritten_sentences.append(simplified)
    
    # Final sentence must end with exclamation
    if rewritten_sentences:
        final_sentence = rewritten_sentences[-1] if len(rewritten_sentences) > 0 else ""
        if final_sentence:
            final_sentence = final_sentence.rstrip() + '!' if not final_sentence.endswith('!') else final_sentence
        rewritten_sentences[-1] = final_sentence
    else:
        rewritten_sentences.append("This is done.")

    return ' '.join(rewritten_sentences)


def main():
    """
    CLI entry point: Parse input, compute score, rewrite text.
    """
    if len(sys.argv) < 2:
        print("Usage: python main.py <text>")
        sys.exit(1)

    text = ' '.join(sys.argv[1:])
    
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    
    if not sentence_contents:
        print("Score: 0 | Rewritten: This is done.")
        return

    score = compute_productivity_index(text)
    rewritten = rewrite_text(sentence_contents)

    print(f"Score: {int(score)} | Rewritten: {rewritten}")

if __name__ == "__main__":
    main()
