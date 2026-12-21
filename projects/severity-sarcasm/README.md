## 🚀 Vikunja Ticket #1: [severity-sarcasm] Core Logic & Unit Tests

This project implements a witty, absurd, and sarcastic risk assessment system for software code.

### 🎯 Objective
Calculate a risk level (1–5) based on:
- Code age (in years)
- Complexity score (1–10)
- Last update date (YYYY-MM-DD)

The output is a numeric risk score, with logic that blends technical rigor with sharp, ironic humor.

### 💡 How It Works

1. **Code Age** → Older code is more melancholic. The system assigns a mood score (10 - age × 2).
2. **Complexity** → Higher complexity = more chaotic. Score multiplied by 3.
3. **Last Update Date** → If over 3 years old, it's a joke. If over 1 year, it's 'ghost-written'.
4. **Sarcasm Factor** → A humorous weighting based on how long it's been untouched.
5. **Final Score** → A weighted average clamped between 1 and 5.

The result is not just a number — it's a judgment with a tone of ironic sarcasm.

### 📚 Test Cases (Witty & Rich)

| Case | Description |
|------|-------------|
| 1 | A 5-year-old, high-complexity piece of code last updated in 2019 — a relic of forgotten ambition. |
| 2 | Fresh, low-complexity — a modern, clean piece of code that could pass a beauty pageant. |
| 3 | Ancient, chaotic — a relic from the Cold War era. This code was written before the internet existed. |
| 4 | New, simple — a masterpiece of minimalism. It doesn’t even have a bug. |
| 5 | Mid-age, moderate — a lukewarm compromise. Like a sandwich with one slice of cheese. |
| 6 | Old, complex — a cursed piece of software that runs on a 1980s PC and only works when the moon is full. |
| 7 | Moderate, stable — a well-kept secret. No one knows who wrote it, but it works. |
| 8 | New, simple — a delightful, clean piece of code. It’s like a well-written poem. |

### 🛠️ Usage

python
risk = calculate_risk(code_age, complexity, last_update_date)
print(f"Risk level: {risk}/5")


### 🧪 Unit Tests

- All test cases are parametrized and cover edge cases.
- Invalid date formats raise clear `ValueError` messages.
- All outputs are clamped between 1 and 5.
- No `time.sleep()` calls — all logic is deterministic.

### 🎭 Tone

The system speaks in sarcasm, irony, and absurdity. It doesn’t just calculate risk — it *judges* code with a dry, witty wit.

> "This code has been abandoned. It's a monument to failure."
> "This code is fresh and simple — a joy to maintain."
> "This code is a lukewarm compromise — like a sandwich with one slice of cheese."

### 📂 Project Structure

- `main.py`: Core logic and function implementation.
- `test_main.py`: Comprehensive unit tests with witty assertions.
- `README.md`: This document.

### 🚀 Next Steps

- Add integration tests with real codebases.
- Expand to support multiple languages.
- Add a CLI interface.
- Introduce a 'sarcasm level' parameter to adjust the tone.

This project is not just about risk — it's about *how we talk about code*.

---

*Written by @dave, Senior Python Engineer at Trashcom.*
*All code is licensed under MIT. Use it with irony.*