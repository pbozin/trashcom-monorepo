import sys
import re
from typing import List, Dict, Tuple

SEVERITY_MAP = {
    'cd': 'Mild',
    'yes': 'Critical',
}

COMPLIANCE_VIOLATION_CODES = {
    'CD_NO_TRAILING_SLASH': 'VC-CD-001',
    'YES_NO_SPACE': 'VC-YE-002',
}

def detect_habits(log_file_path: str) -> Dict[str, List[Dict[str, str]]]:
    """
    Detect compliance violations in a log file.
    Returns a dictionary with severity levels as keys and lists of violation details as values.
    """
    violations = {
        'Mild': [],
        'Critical': [],
    }
    
    # Validate file exists
    try:
        with open(log_file_path, 'r') as file:
            log_content = file.read()
    except FileNotFoundError:
        print(f"Error: File '{log_file_path}' not found.")
        return violations
    
    # Check for trailing slash violation (CD)
    cd_pattern = r'\S+/(?!\S)'
    cd_matches = re.findall(cd_pattern, log_content)
    for match in cd_matches:
        violations['Mild'].append({
            'code': 'VC-CD-001',
            'description': f'No trailing slash found in path: {match}',
            'severity': 'Mild'
        })
    
    # Check for space after 'yes' (YES)
    yes_pattern = r'yes\s+'
    yes_matches = re.findall(yes_pattern, log_content)
    for match in yes_matches:
        violations['Critical'].append({
            'code': 'VC-YE-002',
            'description': f'Space after yes found: {match}',
            'severity': 'Critical'
        })
