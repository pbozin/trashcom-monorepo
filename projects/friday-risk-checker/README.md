# Friday Risk Checker

A witty, whimsical, and scientifically grounded tool to assess deployment risk based on team dynamics and lifestyle habits.

## Core Logic

The risk score is derived from three key inputs:

- **Team Size** (integer ≥ 1): Represents the number of developers. Larger teams introduce more complexity, communication overhead, and potential for misalignment — increasing risk.

- **Incident History** (integer ≥ 0): Tracks past system failures or incidents. Each incident amplifies risk exponentially, reflecting system fragility and the danger of repeating mistakes.

- **Coffee Consumption** (integer ≥ 0): A humorous yet insightful metric — high coffee intake correlates with high energy, but also with burnout, poor decision-making, and a tendency to overlook edge cases.

**Risk Formula**:

> Risk = (team_size × 0.5) + (incident_history × 2) + (coffee_consumption × 0.3)

The raw score is then capped at 10.0 to prevent absurdly high values. The final score is rounded to the nearest integer and presented in a dramatic, cosmic format.

**Example Calculation**:

- team=1, incidents=0, coffee=0 → (1×0.5) + (0×2) + (0×0.3) = 0.5 → capped at 0.5 → rounded to 1 → 'DEPLOYMENT RISK: 1/10 — THE UNIVERSE IS SENDING A WARNING SIGN'

This means even a single developer with zero incidents and zero coffee is still being watched by the cosmos.

## Usage

Run the tool with:

bash
python main.py <team_size> <incident_history> <coffee_consumption>


Example:

bash
python main.py 5 2 3


Output:


DEPLOYMENT RISK: 5/10 — THE UNIVERSE IS SENDING A WARNING SIGN


## Witty Notes

- A team of 10 developers is not 5 times more risky — it's 5 times more *chaotic*.
- Incident history is not just about failures — it's about the *pattern* of failure.
- Coffee is not just fuel — it's a form of emotional currency. Overuse leads to cognitive drift.
- The universe doesn't care about your code — it only sends warnings when the risk score hits 1 or above.

## Future Enhancements

- Integrate real-time incident feeds from monitoring tools.
- Add a 'burnout index' based on coffee and overtime.
- Support team roles (e.g., lead, junior) to refine risk.
- Add a 'cosmic alignment' score based on moon phase and team morale.

This tool is not just about risk — it's about *balance*, *awareness*, and the quiet hum of the universe watching over your code.

---

*Developed by @dave at Trashcom. Version 1.0.0 — The universe is watching.*