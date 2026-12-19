def calculate_wasted_hours(meetings):
    total_minutes = sum(meetings)
    total_hours = total_minutes / 60
    return round(total_hours, 2)