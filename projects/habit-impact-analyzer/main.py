
import re


def analyze_habit_severity(activities: str) -> dict:
    """
    Converts daily activity logs into compliance reports with dramatic severity labels.
    """
    if not activities or not isinstance(activities, str):
        return {'error': 'Input must be a non-empty string'}
    
    # Normalize and split activities
    raw_activities = re.split(r'[ \s,]+', activities.strip())
    activities_list = [act.strip() for act in raw_activities if act.strip()]
    
    # Define valid habits and their severity labels
    severity_map = {
        'drink water': 'critical breach',
        'brush teeth': 'high-risk violation',
        'walk': 'systemic exposure',
        'eat': 'critical breach',
        'sleep': 'high-risk violation',
        'read': 'minimal compliance',
        'work': 'critical breach',
        'exercise': 'systemic exposure',
        'meditate': 'high-risk violation',
        'call': 'critical breach',
        'text': 'minimal compliance',
        'check phone': 'high-risk violation'
    }
    
    # Validate all activities are in the severity_map
    for activity in activities_list:
        if activity.lower() not in severity_map:
            return {'error': 'Invalid habit detected: "' + activity + '"'}
    
    report = []
    for activity in activities_list:
        severity = severity_map.get(activity.lower(), 'unknown habit')
        report.append({
            'activity': activity,
            'severity': severity
        })
    
    return {'activities': report}

# Entry point for CLI or API
if __name__ == '__main__':
    sample_input = 'drink water, brush teeth, walk, eat, sleep, read, work, exercise, meditate, call, text, check phone'
    result = analyze_habit_severity(sample_input)
    print(result)