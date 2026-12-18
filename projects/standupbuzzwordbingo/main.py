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
    '…or perhaps the real issue is that no one’s listening',",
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

if __name__ == '__main__':
    print(json.dumps(generate_standup_output(), indent=2))
