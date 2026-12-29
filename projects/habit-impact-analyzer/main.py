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
            return {'error': f'Invalid habit detected: "{activity}"'}
    
    # Generate compliance report
    report = {
        'activities': [
            {
                'activity': activity,
                'severity': severity_map[activity]
            }
            for activity in activities_list
        ]
    }
    return report