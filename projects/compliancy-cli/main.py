import sys
import re
from typing import List, Dict, Tuple


SEVERITY_MAP = {
    'cd': 'Mild',
    'yes': 'Critical',
}

COMPLIANCE_VIOLATION_CODES = {
    'cd_no_trailing_slash': 'CV-CD-001',
    'yes_no_space': 'CV-YES-001',
}

def detect_habits(log_file_path: str) -> List[Dict[str, str]]:
    """
    Scans a terminal log file for specific habits:
    - 'cd' without a trailing slash
    - 'yes' without a space
    Returns a list of detected habits with severity and violation code.
    """
    habits: List[Dict[str, str]] = []
    
    try:
        with open(log_file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            
            # Pattern for 'cd' without trailing slash
            cd_pattern = r'cd\s*([^/]+)'
            cd_matches = re.findall(cd_pattern, content)
            
            # Pattern for 'yes' without space
            yes_pattern = r'yes\s*\S*'
            yes_matches = re.findall(yes_pattern, content)
            
            # Detect habits
            for match in cd_matches:
                if not match.endswith('/'):  # No trailing slash
                    habits.append({
                        'habit': 'cd_no_trailing_slash',
                        'severity': SEVERITY_MAP.get('cd', 'Unknown'),
                        'violation_code': COMPLIANCE_VIOLATION_CODES['cd_no_trailing_slash'],
                        'example': f"cd {match}"  # Example of the habit
                    })

            for match in yes_matches:
                if not re.search(r'\s', match):  # No space after 'yes'
                    habits.append({
                        'habit': 'yes_no_space',
                        'severity': SEVERิTY_MAP.get('yes', 'Unknown'),
                        'violation_code': COMPLIANCE_VIOLATION_CODES['yes_no_space'],
                        'example': f"yes {match}"  # Example of the habit
                    })

    except FileNotFoundError:
        print(f"Error: File '{log_file_path}' not found.")
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied when reading '{log_file_path}'.")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error reading file: {e}")
        sys.exit(1)
    
    return habits


def main():
    """
    Entry point: Accepts a file path and prints detected habits.
    """
    if len(sys.argv) != 2:
        print("Usage: python main.py <path_to_log_file>")
        sys.exit(1)
    
    log_path = sys.argv[1]
    detected = detect_habits(log_path)
    
    if not detected:
        print("No compliance habits detected. You're a model of excellence!")
    else:
        print(f"\n⚠️  Compliance Alert: Found {len(detected)} habit(s) that need attention:\n")
        for habit in detected:
            print(f"- [{habit['violation_code']}] {habit['habit'].replace('_', ' ').title()} (Severity: {habit['severity']})")
            print(f"  Example: {habit['example']}\n")

if __name__ == "__main__":
    main()