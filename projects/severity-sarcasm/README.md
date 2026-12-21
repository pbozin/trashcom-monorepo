# severity-sarcasm

## Overview
A tool that assigns a *sarcasm severity tier* to change descriptions — from trivial to universe-shattering. Not for actual code reviews. For fun.

## How It Works
- **Tier 1**: Typos, non-critical bug fixes. `No one will notice.`
- **Tier 2**: New features. `This is a big deal, but not catastrophic.`
- **Tier 3**: Core auth changes. `This will cause chaos in the universe.`
- All else defaults to Tier 1.

## Usage Example
python
assess_sarcasm_risk("Adding a new feature to the dashboard")
# → "Tier 2: This is a big deal, but not catastrophic"


*Note: This is not a real risk assessment. It's satire. Use at your own peril (and comedic license).*