def calculate_wasted_time(meeting_times):
    total_time = sum(meeting_times)
    return total_time

def suggest_alternative_activity(total_time):
    activities = {
        '1-2 hours': 'Try meditation or a short walk.',
        '3-4 hours': 'Consider reading a book or learning a new skill.',
        '5+ hours': 'Maybe it's time for a full day off.'
    }
    if total_time < 60:
        return 'Less than an hour? Keep focused!'
    elif total_time < 120:
        return activities['1-2 hours']
    elif total_time < 240:
        return activities['3-4 hours']
    else:
        return activities['5+ hours']
