## Friday Risk Checker

A witty, absurdly serious tool to assess the deployment risk of any software project — because even in the most stable of systems, the universe whispers warnings.

This tool calculates a deployment risk score based on three inputs:

- **Team Size**
  The number of humans involved in the project. More people mean more ideas, more chaos, and more potential for human error. It's not just about size — it's about the *density* of human thought.

- **Incident History**
  How many past deployments have failed or exploded. This is not just a number — it's a history of disasters, of failed promises, of coffee-stained logs. Each incident is a scar on the system’s soul.

- **Coffee Consumption**
  How much caffeine the team drinks. A proxy for alertness, but also for burnout. Too much coffee? The team is awake — but also possibly on the edge of a meltdown.

## Core Logic

The risk score is derived using the formula:

> **Risk Score** = (team_size × 0.5) + (incident_history × 2) + (coffee_consumption × 0.3)

This formula is intentionally weighted:

- **Team Size (×0.5)**: A large team brings more ideas, more collaboration, and more potential for miscommunication. It's a moderate influence — not a disaster, but a subtle pressure.
- **Incident History (×2)**: Past failures are punished heavily. Each incident is a warning from the universe — a signal that something is wrong. The universe doesn’t forgive; it *multiplies*.
- **Coffee Consumption (×0.3)**: A small, almost humorous factor. High coffee intake suggests alertness, but also possible burnout. It's a subtle nod to the human element in software.

The final score is **capped at 10.0**, meaning no deployment can ever be considered 'safe' beyond a certain point — because the universe has a limit.

After calculation, the output is formatted as:

> 'DEPLOYMENT RISK: X/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

Where X is the calculated score, rounded to the nearest integer.

## Example Scenarios

| Team Size | Incident History | Coffee | Risk Score |
|----------|------------------|--------|------------|
| 1 | 0 | 0 | 1/10 — The universe sends a warning sign (minimal risk)
| 3 | 1 | 2 | 4/10 — A moderate warning, but not yet critical
| 5 | 3 | 3 | 9/10 — The universe is screaming, deploy at your own risk
| 10 | 5 | 10 | 10/10 — The universe has reached its limit. Deploy only if you are prepared to face the void.

## Witty Philosophy

This tool doesn’t just calculate risk — it *performs ritual*. Every deployment is a ceremony. And every risk score is a prayer to the universe.

If the universe sends a warning sign, it’s not because of code.

It’s because the team is too human.

And that’s the point.

---

*Developed by @dave at Trashcom — where we believe software should be both functional and absurd.*