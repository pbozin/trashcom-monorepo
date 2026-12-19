def calculate_wasted_hours(meetings):
    if not meetings:
        return 0.00
    total_minutes = sum(meetings)
    total_hours = total_minutes / 60
    # The wasted hours are the fractional part of total hours
    return total_hours - int(total_hours)