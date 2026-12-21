import sys

def parse_actions(input_data):
    """
    Parse raw input into a list of actions.
    Handles edge cases: empty input, malformed data, and whitespace.
    """
    if not input_data or not input_data.strip():
        return []
    
    lines = input_data.strip().split('\n')
    actions = []
    for line in lines:
        line = line.strip()
        if line and not line.startswith('#'):
            # Check if line contains a coffee_maker action with duration
            if line.startswith('coffee_maker') and 'duration:' in line:
                duration_part = line.split('duration:')
                if len(duration_part) > 1:
                    duration_value = duration_part[1].strip()
                    if duration_value == 'None':
                        continue  # Skip invalid duration
            actions.append(line)
    return actions


def classify_action(action):
    """
    Classify an action as minor or major violation based on policy.
    Major violations are those that contain keywords indicating critical issues.
    """
    major_keywords = ['disable', 'remove', 'delete', 'off', 'shutdown']
    action_lower = action.lower()
    for keyword in major_keywords:
        if keyword in action_lower:
            return 'major'
    return 'minor'


def generate_report(actions):
    """
    Generate a formatted compliance report.
    Highlights major violations in the output.
    """
    if not actions:
        return "No actions provided. Compliance report is empty."
    
    report_lines = []
    for action in actions:
        severity = classify_action(action)
        if severity == 'major':
            report_lines.append(f'⚠️  {action}')
        else:
            report_lines.append(f'✅ {action}')
    return '\n'.join(report_lines)


def main():
    """
    Main CLI entry point.
    Accepts input from stdin, parses it, and outputs a formatted report.
    """
    input_data = sys.stdin.read()
    actions = parse_actions(input_data)
    report = generate_report(actions)
    print(report)

if __name__ == '__main__':
    main()