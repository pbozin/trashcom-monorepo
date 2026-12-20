## Friday Risk Checker

A witty, whimsical tool that evaluates the deployment risk of any software project using a blend of team dynamics, incident history, and coffee consumption.

### Core Logic

The risk score is derived from three symbolic yet meaningful inputs:

- **Team Size** (integer ≥ 1): Represents the number of developers. A larger team introduces more complexity, coordination overhead, and potential for miscommunication — all of which increase deployment risk. Each team member contributes 0.5 to the risk score.

- **Incident History** (integer ≥ 0): Tracks past incidents (e.g., bugs, outages, deployment failures). Each incident amplifies risk exponentially — doubling the impact (multiplied by 2). This reflects how past failures create a psychological and operational inertia that makes future deployments more fragile.

- **Coffee Consumption** (integer ≥ 0): A symbolic measure of team energy and alertness. High coffee intake correlates with high activity and overwork, which can lead to burnout and poor decision-making. It contributes 0.3 to the risk score per unit, reflecting the delicate balance between energy and sustainability.

**Risk Formula**:

> risk_score = (team_size × 0.5) + (incident_history × 2) + (coffee_consumption × 0.3)

The raw score is then capped at 10.0 to prevent absurdly high values. The final score is rounded to the nearest integer and presented in a dramatic, poetic format.

### Output Format

The tool outputs a string in the format:

> DEPLOYMENT RISK: X/10 — THE UNIVERSE IS SENDING A WARNING SIGN

Where X is the calculated risk score (rounded to the nearest integer).

### Example Scenarios

| Team Size | Incidents | Coffee | Risk Score |
|----------|-----------|--------|------------|
| 1 | 0 | 0 | 1 |
| 5 | 2 | 5 | 7 |
| 10 | 5 | 10 | 10 |
| 20 | 10 | 20 | 10 |
| 3 | 1 | 0 | 3 |
| 1 | 0 | 0 | 1 |

> Note: A score of 10/10 is a cosmic emergency — the universe is screaming, and you must pause, breathe, and reevaluate.

### Usage

Run the tool with three arguments:

bash
python main.py <team_size> <incident_history> <coffee_consumption>


Example:

bash
python main.py 5 2 5


Output:

> DEPLOYMENT RISK: 7/10 — THE UNIVERSE IS SENDING A WARNING SIGN

### Witty Philosophy

In a world where code runs on servers and coffee runs on caffeine, the real risk isn’t in bugs — it’s in the human element. This tool celebrates the absurdity of software engineering: a team of 10 developers, 5 past incidents, and 10 cups of coffee might seem stable… but the universe whispers: *you’re already over the edge.*

So drink wisely. Deploy with care. And never underestimate the power of a well-placed cup of coffee — or a well-structured test suite.

---

*This tool is not affiliated with any coffee brand. It is, however, deeply inspired by the rituals of the modern dev team.*