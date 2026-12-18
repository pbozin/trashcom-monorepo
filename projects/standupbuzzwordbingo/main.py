import random
import json

BUZZWORDS = [
    'synergy', 'velocity', 'agility', 'innovation', 'disruption',
    'synergy', 'pivot', 'velocity', 'empowerment', 'alignment',
    'catalyst', 'velocity', 'ownership', 'transformation', 'excellence'
]

ACTION_ITEMS = [
    'Optimize the KPIs for Q4',
    'Revisit the roadmap to ensure alignment with market shifts',
    'Refine our onboarding process to reduce friction',
    'Launch a pilot for the new feature in the next sprint',
    'Conduct a deep dive into user feedback from beta testing',
    'Streamline the approval workflow to cut bottlenecks',
    'Identify and eliminate redundant meetings',
    'Develop a new onboarding flow with real-time feedback loops',
    'Introduce a weekly standup to track progress and blockers',
    'Map out dependencies to improve cross-team coordination',
    'Automate the reporting pipeline to reduce manual effort',
    'Reevaluate our success metrics to ensure they reflect real outcomes',
    'Create a shared vision document to unify team goals',
    'Prototype a new UI component to improve user experience',
    'Establish a feedback loop with stakeholders to validate assumptions'
]

PASSIVE_AGGRESSIVE_FOLLOWUPS = [
    '…or just let the data speak for itself',
    '…or maybe we should just wait for the market to catch up',
    '…or perhaps the problem is not in the process, but in the people',
    '…or maybe we’re all just overcomplicating things',
    '…or perhaps the real issue is that no one’s listening',
    '…or maybe the solution is already in the backlog',
    '…or just let the numbers do the talking',
    '…or maybe we’re all just chasing shadows',
    '…or perhaps the real problem is that we don’t have a clear vision',
    '…or maybe the issue is that we’re not measuring the right things'
]

def generate_standup_output():
    buzzword = random.choice(BUZZWORDS)
    action_item = random.choice(ACTION_ITEMS)
    followup = None
    if random.random() < 0.1:
        followup = random.choice(PASSIVE_AGGRESSIVE_FOLLOWUPS)
    return {
        'emoji': '🚀',
        'buzzword': buzzword,
        'action_item': action_item,
        'followup': followup
    }

def parse_args():
    import argparse
    parser = argparse.ArgumentParser(description='Generate a standup report with corporate jargon and emojis.')
    parser.add_argument('--buzzword', type=str, help='Specify a custom buzzword (default: random).')
    parser.add_argument('--action', type=str, help='Specify a custom action item (default: random).')
    parser.add_argument('--followup', type=str, help='Specify a custom passive-aggressive followup (default: random).')
    parser.add_argument('--dry-run', action='store_true', help='Output a dry run without actual generation.')
    try:
        args = parser.parse_args()
        # Validate inputs
        if args.buzzword is not None and not isinstance(args.buzzword, str):
            raise argparse.ArgumentTypeError('buzzword must be a string')
        if args.action is not None and not isinstance(args.action, str):
            raise argparse.ArgumentTypeError('action must be a string')
        if args.followup is not None and not isinstance(args.followup, str):
            raise argparse.ArgumentTypeError('followup must be a string')
        return args
    except SystemExit:
        # If parse_args raises SystemExit due to invalid args, we don't want to propagate it
        # Instead, we return a safe default
        return parser.parse_args([])

if __name__ == '__main__':
    args = parse_args()
    if args.dry_run:
        print(json.dumps({
            'emoji': '🚀',
            'buzzword': 'synergy',
            'action_item': 'Revisit the roadmap to ensure alignment with market shifts',
            'followup': None
        }, indent=2))
    else:
        result = generate_standup_output()
        print(json.dumps(result, indent=2))
