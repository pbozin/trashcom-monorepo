## 🚀 Vikunja Ticket #1: [compliancy-cli] Core Detection Logic

### Overview

`compliancy-cli` is a terminal log analyzer that detects common developer habits in command-line logs. It identifies two key compliance violations:

1. **`cd` without a trailing slash** — A sign of sloppy directory navigation.
2. **`yes` without a space** — A dangerous habit that can lead to unintended script execution.

The tool outputs a list of detected habits with severity ratings and fictional compliance violation codes.

### Features

- Detects `cd` commands without trailing slashes
- Detects `yes` commands without spaces
- Assigns severity ratings (Mild / Critical)
- Generates fictional violation codes (e.g., CV-CD-001)
- Prints detailed, witty examples of detected habits
- Handles file not found and permission errors gracefully

### Usage

bash
python main.py <path_to_log_file>


Example:

bash
python main.py terminal.log


### Output Example


⚠️  Compliance Alert: Found 2 habit(s) that need attention:

- [CV-CD-001] CD No Trailing Slash (Severity: Mild)
  Example: cd data

- [CV-YES-001] Yes No Space (Severity: Critical)
  Example: yes install


### Why This Matters

These habits, while seemingly minor, can lead to:
- Accidental directory jumps
- Unintended script execution (e.g., `yes` in a loop)
- Poor codebase navigation

By catching these early, developers can adopt better practices and avoid costly mistakes.

### Future Enhancements

- Add support for regex patterns
- Integrate with CI/CD pipelines
- Add habit scoring and trend analysis
- Support for multiple log formats (JSON, CSV)

---

*Built with Python 3.11 | Designed by @dave at Trashcom*