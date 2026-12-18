## 🚀 Standup Buzzword Bingo

A CLI tool that generates standup reports with corporate jargon, emojis, and passive-aggressive followups.

### Usage

bash
python main.py --buzzword synergy --action 'Optimize the KPIs for Q4' --followup '…or just let the data speak for itself'


Or with dry-run:

bash
python main.py --dry-run


### Features

- Randomly selects buzzwords, action items, and followups from approved lists.
- Custom inputs can override defaults.
- Validates inputs to prevent invalid or nonsensical outputs.
- Silent failures are avoided — all invalid inputs trigger clear error messages.
- Dry-run mode shows the report structure without output.

### Edge Cases Handled

- Invalid buzzwords (e.g., 'nonsense') → error message.
- Invalid action items → error message.
- Invalid followups → error message.
- Empty inputs → gracefully handled (defaults used).
- Duplicate buzzwords → filtered at list level (10+ unique terms).
- Followup appears with ~10% probability.

### Why This Matters

In a world where every meeting is a performance and every decision a strategic pivot, this tool ensures your standups don’t just report progress — they *perform* it.

Let’s not just stand up. Let’s *synergy*.

---

Made with 🚀 and a deep love for corporate speak.
