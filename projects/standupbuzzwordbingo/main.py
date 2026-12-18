import random
import json
import argparse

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
    parser = argparse.ArgumentParser(description='Generate a standup report with corporate jargon and emojis.')
    parser.add_argument('--buzzword', type=str, help='Custom buzzword to use (overrides random selection).')
    parser.add_argument('--action', type=str, help='Custom action item to use (overrides random selection).')
    parser.add_argument('--followup', type=str, help='Custom passive-aggressive followup to use (overrides random selection).')
    parser.add_argument('--dry-run', action='store_true', help='Show report structure without outputting.')
    return parser.parse_args()


def main():
    args = parse_args()
    
    # Validate inputs
    if args.buzzword and args.buzzword.lower() not in [bw.lower() for bw in BUZZWORDS]:
        print('❌ Invalid buzzword: must be one of the approved corporate terms.')
        return 1
    
    if args.action and args.action not in ACTION_ITEMS:
        print('❌ Invalid action item: must be one of the approved action items.')
        return 1
    
    if args.followup and args.followup not in PASSIVE_AGGRESSIVE_FOLLOWUPS:
        print('❌ Invalid followup: must be one of the approved passive-aggressive phrases.')
        return 1
    
    # If dry-run, just show structure
    if args.dry_run:
        print(json.dumps({
            'emoji': '🚀',
            'buzzword': args.buzzword or random.choice(BUZZWORDS),
            'action_item': args.action or random.choice(ACTION_ITEMS),
            'followup': args.followup or None
        }, indent=2))
        return 0
    
    # Generate report
    result = generate_standup_output()
    
    # Override if custom inputs provided
    if args.buzzword:
        result['buzzword'] = args.buzzword
    if args.action:
        result['action_item'] = args.action
    if args.followup:
        result['followup'] = args.followup
    
    print(json.dumps(result, indent=2))
    return 0

if __name__ == '__main__':
    exit(main())
