# panic-router

## Overview

`panic-router` is a whimsical Python tool that turns ordinary events into escalating, absurd incident reports. It parses input text, detects time references (like 'at 3am'), and generates a cascading sequence of increasingly ridiculous events — each with a timestamp that grows more absurd over time.

Perfect for debugging, storytelling, or just making your team laugh during meetings.

## How It Works

1. **Input Parsing**: The tool scans your input for time references (e.g., 'at 3am', 'during 10pm') and extracts a base time.
2. **Cascade Generation**: It builds a sequence of four escalating events:
   - The original input
   - A mundane oversight (e.g., forgotten door)
   - A cosmic-level issue (e.g., moon emitting hums)
   - A sentient squirrel disconnecting the internet
3. **Timestamps**: Each event is assigned a timestamp, increasing by 10 minutes, 1 hour, and then 2 days — ensuring the absurdity grows with time.

## Usage Example

python
print(generate_incident_report('coffee spilled'))
# Output:
{
  "incident_report": {
    "initial_input": "coffee spilled",
    "cascade": [
      {"level": 1, "event": "coffee spilled", "timestamp": "2025-04-05 09:15 AM"},
      {"level": 2, "event": "Someone forgot to lock the door — a critical oversight that began at 09:15 AM.", "timestamp": "2025-04-05 09:25 AM"},
      {"level": 3, "event": "The moon is now in a bad mood and has begun to emit low-frequency hums that interfere with Wi-Fi signals.", "timestamp": "2025-04-05 10:25 AM"},
      {"level": 4, "event": "The internet has been disconnected — not by a router, but by a sentient squirrel named Sir Reginald who is currently judging the world.", "timestamp": "2025-04-07 10:25 AM"}
    ]
  }
}


Use it with any string — from 'email sent at 3am' to 'I dropped my keys'. The more mundane, the more delightful the cascade.