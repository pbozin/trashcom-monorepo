## SlackSeverity Tool

A witty, deterministic severity level detector for Slack messages using only Python standard library.

### How it works

The tool parses a message snippet and assigns a severity level based on keywords and context. It uses only standard library modules (`re`, `string`, `sys`, `itertools`) and produces rich, humorous responses.

### Severity Levels

- **Tier 1**: The most trivial, often a typo or vague message.
- **Tier 2**: A minor incident, like a software crash.
- **Tier 3**: A real emergency, like a fire or urgent alert.
- **Tier 4**: A ghostly or absurd message — vague, unimportant, or surreal.

### Example Outputs

- Input: 'I forgot to send the report' → Output: 'Tier 1: You're not even a real person, just a typo in a memo.'
- Input: 'Urgent: Fire in the kitchen' → Output: 'Tier 3: Your coffee is now a hazard, and you didn't even notice.'
- Input: 'Hello' → Output: 'Tier 4: You're just a ghost in a chat, please stop being so vague.'

### Rules

- All logic is deterministic: identical input always produces identical output.
- Only standard library modules are used.
- Messages are rich, witty, and detailed — never generic or placeholder.

### Usage

python
from main import severity_level

print(severity_level('I forgot to send the report'))
# Output: Tier 1: You're not even a real person, just a typo in a memo.


### Development

- File: `main.py` contains the core logic.
- File: `test_main.py` contains unit tests for correctness and determinism.

This tool is designed to be both functional and entertaining — it doesn't just classify messages, it *reacts* to them with personality.