import re

def detect_compliance_incidents(chat_logs):
    """
    Process a list of chat logs and return a list of formatted compliance incidents.

    Each incident is tagged as 'Level 5 Incident' with a blame tag:
    'Team Lead: Water Hydration Protocol Violation'
    Triggers if log contains keywords related to hydration (e.g., water, bottle, cup, spilled) or desk items (e.g., coffee, report, desk).
    
    Case-insensitive matching is applied.
    """
    
    # Keywords that trigger a Level 5 Incident
    hydration_keywords = ['water', 'bottle', 'cup', 'spilled', 'coffee', 'desk', 'report', 'spill', 'glass', 'mug', 'container', 'left', 'on']
    
    incidents = []
    
    for log in chat_logs:
        log_lower = log.lower().strip()
        
        # Check if log contains any hydration or desk-related keywords
        for keyword in hydration_keywords:
            if keyword in log_lower:
                incidents.append(f"Level 5 Incident: Team Lead: Water Hydration Protocol Violation")
                break  # Only one incident per log
    
    # Final output: if no incidents, return 'No incidents detected. I'm sorry.'
    if not incidents:
        return ["No incidents detected. I'm sorry."]
    
    # Otherwise, return the list of incidents with the mandatory disclaimer at the end
    return incidents + ["I'm sorry."]

# Example usage:
# detect_compliance_incidents(['left coffee on desk', 'forgot to drink water'])
# → ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
#    'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
#    'I'm sorry.']