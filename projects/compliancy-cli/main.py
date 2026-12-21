def detect_habits(log_file_path):
    habits = []
    with open(log_file_path, 'r') as file:
        for line in file:
            line = line.strip()
            # Check for 'cd' without trailing slash
            if 'cd' in line and not line.endswith('/'):
                habits.append({
                    'habit': 'cd without trailing slash',
                    'severity': 'high',
                    'violation_code': 'VC-CD-001'
                })
            # Check for 'yes' without space
            if 'yes' in line and line.find('yes') != line.rfind('yes') and not line[line.find('yes'):].strip().startswith(' '):
                habits.append({
                    'habit': 'yes without space',
                    'severity': 'medium',
                    'violation_code': 'VC-YES-001'
                })
    return habits

if __name__ == '__main__':
    import sys
    if len(sys.argv) != 2:
        print('Usage: python main.py <log_file_path>')
        sys.exit(1)
    log_path = sys.argv[1]
    results = detect_habits(log_path)
    for result in results:
        print(f"{result['habit']} ({result['severity']}): {result['violation_code']}")