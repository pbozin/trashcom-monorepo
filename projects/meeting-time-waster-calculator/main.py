import random

def get_meeting_duration(seniority, department):
    """
    Returns a meeting duration (30-90 minutes) based on seniority and department,
    with Mid in Engineering defaulting to 60 minutes.
    """
    # Base durations with seniority and department weighting
    base_durations = {
        ('Junior', 'HR'): 45,
        ('Junior', 'Engineering'): 40,
        ('Junior', 'Finance'): 50,
        ('Mid', 'HR'): 55,
        ('Mid', 'Engineering'): 60,
        ('Mid', 'Finance'): 70,
        ('Senior', 'HR'): 65,
        ('Senior', 'Engineering'): 75,
        ('Senior', 'Finance'): 85,
    }
    
    # Default to 60 if not in base
    duration = base_durations.get((seniority, department), 60)
    
    # Ensure duration is between 30 and 90
    duration = max(30, min(90, duration))
    
    excuses = [
        'I was reviewing the quarterly KPIs',
        'I had a mandatory team sync',
        'I was finalizing the budget proposal',
        'I needed to approve a travel request',
        'I was debugging a critical bug that took 3 hours',
        'I was on a Zoom call with the CFO about the new policy',
        'I had a sudden family emergency',
        'I was preparing for the next sprint retrospective',
        'I was reviewing the last quarter’s burn rate',
        'I was discussing the new AI integration roadmap',
        'I was finalizing the onboarding checklist for new hires',
        'I had a meeting with the legal team about compliance',
        'I was waiting for the backend API to respond',
        'I was helping a colleague with their code review',
        'I was caught in a 10-minute traffic jam'
    ]
    
    excuse = random.choice(excuses)
    
    return f'Meeting duration: {duration} minutes (Seniority: {seniority}, Department: {department}, Excuse: {excuse})'

# Example usage (for testing)
if __name__ == '__main__':
    print(get_meeting_duration('Mid', 'Engineering'))
    print(get_meeting_duration('Senior', 'Finance'))
    print(get_meeting_duration('Junior', 'HR'))