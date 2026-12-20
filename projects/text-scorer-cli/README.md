## Text Scorer CLI

A command-line tool to compute a **Productivity Index** and rewrite text based on linguistic patterns.

### Features
- Computes a score from 0 to 100 based on:
  - Average sentence length (penalized)
  - Punctuation density (rewarded)
  - Capitalization frequency (penalized)
- Rewrites text to:
  - Max 3 concise sentences
  - Final sentence ends with exclamation
  - Removes redundant words (e.g., 'very', 'a', 'the', 'is')

### Usage
bash
python main.py "The meeting was long. We discussed many topics. It was productive."


### Output Example

Score: 75 | Rewritten: The meeting was long. We discussed many topics. It was productive!


### Input Rules
- Input: A paragraph of text (e.g., 'The meeting was long. We discussed many topics. It was productive.')
- Output:
  - If score ≥ 60: no rewrite
  - If score < 60: rewrite with concise sentences, final sentence ends with exclamation

### Logic
- **Score Formula**: `Score = (100 - 0.5×avg_sentence_length) + (2×punctuation_density) - (1×capitalization_frequency)`
- **Rewrite Rules**:
  - Max 3 sentences
  - Final sentence must end with exclamation
  - Remove redundant words (e.g., 'very', 'a', 'the', 'is', 'was')

### Development Notes
- All logic uses standard library only (no external dependencies)
- Regex patterns are carefully escaped to avoid syntax errors
- Tests validate both high and low score scenarios
- Final output is always formatted with exclamation in the last sentence

> *Built with wit, precision, and a love for clean, concise language.*