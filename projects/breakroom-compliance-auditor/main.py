import argparse
from core_logic import audit_breakroom_appliance_quotas

def main():
    parser = argparse.ArgumentParser(description='Breakroom Compliance Auditor CLI Tool')
    parser.add_argument('--quota', type=int, required=True, help='Quota threshold for breakroom appliances')
    args = parser.parse_args()

    try:
        audit_breakroom_appliance_quotas(args.quota)
    except ValueError as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()