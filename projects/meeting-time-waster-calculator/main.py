import random

def get_meeting_duration(seniority, department):
    """
    Returns a meeting duration (30-90 minutes) based on seniority and department,
    with Mid in Engineering defaulting to 60 minutes.
    
    Handles invalid inputs by returning an error message.
    If no input is provided, defaults to Mid, Engineering.
    """
    # Valid seniority and department lists
    valid_seniority = ['Junior', 'Mid', 'Senior']
    valid_department = ['HR', 'Engineering', 'Finance']
    
    # Validate inputs
    if not seniority or seniority not in valid_seniority:
        return 'Error: Invalid input'
    if not department or department not in valid_department:
        return 'Error: Invalid input'
    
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
        'I was caught in a 10-minute traffic jam',
        'I was arguing with a Slack bot about its new features',
        'I was trying to convince the CTO that coffee is a productivity tool',
        'I was waiting for a colleague to respond to a 10-second email',
        'I was on a call with a vendor who didn’t answer',
        'I was stuck in a meeting that lasted 10 minutes but felt like 2 hours'
    ]
    
    excuse = random.choice(excuses)
    
    return f'Meeting duration: {duration} minutes (Seniority: {seniority}, Department: {department}, Excuse: {excuse})'

# CLI interface
if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Calculate meeting duration based on seniority and department.')
    parser.add_argument('--seniority', choices=['Junior', 'Mid', 'Senior'], required=False, help='Seniority level (Junior, Mid, Senior)')
    parser.add_argument('--department', choices=['HR', 'Engineering', 'Finance'], required=False, help='Department (HR, Engineering, Finance)')
    
    args = parser.parse_args()
    
    # If no arguments provided, default to Mid, Engineering
    if not args.seniority and not args.department:
        print(get_meeting_duration('Mid', 'Engineering'))
    elif args.seniority and args.department:
        print(get_meeting_duration(args.seniority, args.department))
    else:
        print('Error: Invalid input')