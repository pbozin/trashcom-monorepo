import datetime

def calculate_risk_score(date, meetings):
    """
    Calculate risk score based on whether today is Friday and if meetings are scheduled.
    
    Args:
        date (datetime.date): Today's date.
        meetings (list): List of meeting objects or strings (e.g., ['10:00 AM', '11:30 AM']).
    
    Returns:
        int: Risk score (0-10):
            - 8 if today is Friday AND at least one valid meeting exists (non-empty, non-None strings).
            - 3 if today is Friday AND no valid meetings.
            - 0 otherwise (e.g., non-Friday).
    """
    is_friday = date.weekday() == 4

    # Validate meetings: skip empty or invalid entries, count valid ones
    valid_meetings = [m for m in meetings if m is not None and m != '']
    has_valid_meetings = len(valid_meetings) > 0

    # Raise ValueError if invalid input (None or empty string) is present
    if any(m is None or m == '' for m in meetings):
        raise ValueError("Invalid meeting time: meeting cannot be None or empty string.")

    if is_friday and has_valid_meetings:
        return 8
    elif is_friday and not has_valid_meetings:
        return 3
    else:
        return 0


def main():
    import argparse

    parser = argparse.ArgumentParser(description='Check if it’s safe to deploy on Friday based on meeting schedule.')
    parser.add_argument('--meeting', type=str, help='Meeting time (e.g., 14:00). If empty or invalid, raises error.')

    args = parser.parse_args()

    # Today's date
    today = datetime.date.today()

    # Parse meeting input
    meeting_times = []
    if args.meeting:
        meeting_times = [args.meeting]
    else:
        meeting_times = []

    try:
        score = calculate_risk_score(today, meeting_times)
        if score <= 7:
            print('Safe to deploy. Celebrate! 🎉')
        else:
            print('AUDIT WARNING: Risk score is 8+!')
    except ValueError as e:
        print(f'❌ Invalid input: {e}')

if __name__ == '__main__':
    main()