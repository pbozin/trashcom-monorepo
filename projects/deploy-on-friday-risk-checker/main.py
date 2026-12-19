import datetime
import sys


def calculate_risk_score(date, meetings):
    """
    Calculate risk score based on whether today is Friday and if meetings are scheduled.
    
    Args:
        date (datetime.date): Today's date.
        meetings (list): List of meeting objects or strings (e.g., ['10:00 AM', '11:30 AM']).
    
    Returns:
        int: Risk score (0-10):
            - 8 if today is Friday AND meetings exist.
            - 3 if today is Friday AND no meetings.
            - 0 otherwise (e.g., non-Friday).
    """
    is_friday = date.weekday() == 4
    has_meetings = len(meetings) > 0 and any(meeting for meeting in meetings if meeting is not None and meeting != '')
    
    if is_friday and has_meetings:
        return 8
    elif is_friday and not has_meetings:
        return 3
    else:
        return 0


def main():
    """
    CLI entry point: parses command-line argument for meeting schedule and outputs risk message.
    """
    if len(sys.argv) < 2:
        print('❌ Missing meeting time. Usage: python main.py --meeting=14:00')
        sys.exit(1)
    
    meeting_arg = None
    for arg in sys.argv[1:]:
        if arg.startswith('--meeting='):
            meeting_arg = arg.replace('--meeting=', '').strip()
            break
    
    if not meeting_arg:
        print('❌ Invalid or missing meeting time. Use --meeting=HH:MM format.')
        sys.exit(1)
    
    try:
        # Validate meeting time format (HH:MM)
        if ':' not in meeting_arg or len(meeting_arg.split(':')) != 2:
            raise ValueError('Invalid time format. Use HH:MM.')
        hours, minutes = meeting_arg.split(':')
        if not (hours.isdigit() and minutes.isdigit()) or not (0 <= int(hours) < 24) or not (0 <= int(minutes) < 60):
            raise ValueError('Invalid time values.')
    except ValueError as e:
        print(f'❌ Invalid meeting time: {e}')
        sys.exit(1)
    
    # Today's date
    today = datetime.date.today()
    
    # Calculate risk score
    score = calculate_risk_score(today, [meeting_arg])
    
    if score <= 7:
        print('Safe to deploy. Celebrate! 🎉')
    else:
        print('AUDIT WARNING: Risk score is 8+!')
        print('────────────────────────────')

if __name__ == '__main__':
    main()