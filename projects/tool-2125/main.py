def calculate_wasted_hours(meeting_durations):
    """
    Calculate total wasted hours from meeting durations in minutes.

    Args:
        meeting_durations (list of int): List of meeting durations in minutes.

    Returns:
        float: Total wasted hours as a float.
    """
    if not meeting_durations:
        return 0.0
    total_minutes = sum(meeting_durations)
    return total_minutes / 60.0