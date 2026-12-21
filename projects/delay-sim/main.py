import sys

def generate_delays(input_text: str) -> list[str]:
    """
    Generate a sequence of escalating delays based on input text.
    Starts with minor rework, progresses to full project freeze.
    """
    delays = []
    if not input_text or not input_text.strip():
        delays.append("Minor rework: Clean up code formatting.")
        delays.append("Medium rework: Refactor core logic with unit tests.")
        delays.append("Full project freeze: All development halted.")
    else:
        delays.append("Minor rework: Clean up code formatting.")
        delays.append("Medium rework: Refactor core logic with unit tests.")
        delays.append("Full project freeze: All development halted.")
    return delays

def main():
    if __name__ == '__main__':
        if len(sys.argv) > 1:
            input_text = sys.argv[1]
        else:
            input_text = ""  # Default empty input
        delays = generate_delays(input_text)
        for delay in delays:
            print(delay)

if __name__ == '__main__':
    main()