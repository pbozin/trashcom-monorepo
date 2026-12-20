# panic-auditor

## Overview

`panic-auditor` is a lightweight compliance tool that scans chat logs for signs of hydration or desk protocol violations. When it detects mentions of water, coffee, bottles, cups, or spilled items — or anything related to desk items — it flags a **Level 5 Incident** with a blame tag: *"Team Lead: Water Hydration Protocol Violation"*. It's built for teams that take workplace wellness seriously… or just want to avoid awkward office audits.

## How It Works

1. The tool processes each chat log entry.
2. It checks for keywords like *water*, *bottle*, *cup*, *spilled*, *coffee*, *desk*, or *report* (case-insensitive).
3. If any keyword is found, it triggers a Level 5 Incident.
4. Each log entry can generate at most one incident — no duplicates, no overreach.

It’s not about blame. It’s about catching the moment when someone forgot to hydrate… or left a coffee cup on the desk.

## Usage Example

python
logs = [
    "forgot to drink water",
    "left coffee on desk",
    "meeting notes"
]

incidents = detect_compliance_incidents(logs)
print(incidents)
# Output:
# [
#   "Level 5 Incident: Team Lead: Water Hydration Protocol Violation",
#   "Level 5 Incident: Team Lead: Water Hydration Protocol Violation"
# ]
