## Friday Frenzy Checker

A witty, deterministic tool that calculates the risk of a Friday frenzy based on team mood, coffee consumption, and meeting length.

### How It Works

The tool uses a deterministic formula:

> risk_score = (mood_weight * coffee_factor) + (meeting_length_factor)

Where:
- **Mood Weight**: high=1.0, medium=0.5, low=0.1
- **Coffee Factor**: 3+ cups=1.0, 1-2 cups=0.5, 0 cups=0.1
- **Meeting Length Factor**: >3 hours=1.0, 1-3 hours=0.5, <1 hour=0.1

The final output is a rich, humorous message with a precise probability.

### Example Outputs

- **Critical**: *'Critical: 98% chance of spontaneous server meltdown — the coffee is too hot, the code is too old, and the team is too excited to care'*
- **Moderate**: *'Moderate: 55% chance of delayed rollout — the team is humming, the code is dancing, and the server is just waiting for a coffee break'*
- **Low**: *'Low: 12% chance of minor hiccup — the meeting is short, the coffee is light, and the system is still breathing'*
- **Negligible**: *'Negligible: 3% chance of a silent, unnoticed glitch — the team is calm, the coffee is cold, and the server is asleep'*

### Usage

python
result = calculate_risk('high', 3, 4)
print(result)
# Output: Critical: 98% chance of spontaneous server meltdown — the coffee is too hot, the code is too old, and the team is too excited to care


### Error Handling

If any input is invalid (e.g., negative values), the function raises a `ValueError` with the message:

> 'Invalid input: one or more values out of expected range'

### Features

- ✅ Deterministic risk formula
- ✅ Rich, witty, technically detailed messages
- ✅ Comprehensive input validation
- ✅ Full pytest coverage
- ✅ No external dependencies
- ✅ No time.sleep() calls
- ✅ All outputs are strings
- ✅ All cases are deterministic

### Development Notes

- All code is standard-library only
- No external libraries or dependencies
- All tests are unit tests with full coverage
- The risk messages are crafted to be both technically accurate and humorously vivid

### Future Enhancements

- Add support for team size and snack consumption
- Introduce a 'frenzy level' metric
- Add integration with Slack or email alerts
- Support for historical data and trend analysis

---

*Built with love, coffee, and a touch of chaos.*