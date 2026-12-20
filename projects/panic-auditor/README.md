## 🚨 Panic Auditor: Core Logic Implementation

A lightweight compliance auditor that detects violations of hydration and desk protocol from team chat logs.

### 🎯 Purpose
Identify when team members fail to follow hydration or desk item protocols—such as leaving coffee on desks or forgetting to drink water—by scanning chat logs.

### 🔍 How It Works
- Scans each chat log for keywords related to hydration (e.g., water, bottle, cup) or desk items (e.g., coffee, report).
- If any keyword is found, it flags a 'Level 5 Incident' with blame assigned to the Team Lead.
- Case-insensitive matching ensures all variations (e.g., 'WATER', 'water bottle') are caught.

### ✅ Acceptance Criteria
- Input: List of chat logs → Output: List of formatted incidents (or empty list if none).
- Keywords: water, bottle, cup, spilled, coffee, desk, report.
- All incident messages are identical: 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation'.

### 📚 Example Cases
| Input | Output |
|------|--------|
| ['forgot to drink water'] | ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation'] |
| ['left coffee on desk'] | ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation'] |
| ['meeting notes', 'good morning'] | [] |
| ['left coffee on desk', 'forgot to drink water'] | [incident, incident] |
| ['coffee spilled on report', 'water bottle was full'] | [incident, incident] |

### 🛠️ Technical Details
- Uses standard Python libraries (no external dependencies).
- All logic is in `main.py`.
- Unit tests in `test_main.py` cover edge cases, case sensitivity, and keyword coverage.

### 🚀 Next Steps
- Add integration with chat platforms (e.g., Slack, Teams).
- Expand incident types (e.g., 'Desk Clutter', 'Hydration Gap').
- Add severity levels and auto-reminders.

> *Panic Auditor is not a substitute for real leadership. But it does make Team Leads look very, very guilty.*