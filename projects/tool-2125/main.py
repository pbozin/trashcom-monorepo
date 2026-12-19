def calculate_wasted_hours(meetings):
    if not meetings:
        return 0.00
    total_minutes = sum(meetings)
    total_hours = total_minutes / 60
    # The wasted hours are the total hours minus the integer part (full hours)
    return total_hours - int(total_hours)