import pytest
import json
import argparse
from main import generate_standup_output, parse_args, main

# Test that output is a dictionary with required keys
def test_output_structure():
    result = generate_standup_output()
    assert isinstance(result, dict)
    assert 'emoji' in result
    assert 'buzzword' in result
    assert 'action_item' in result
    assert 'followup' in result or result['followup'] is None

# Test that buzzword is from the list
def test_buzzword_list():
    result = generate_standup_output()
    buzzword = result['buzzword']
    buzzwords = [
        'synergy', 'velocity', 'agility', 'innovation', 'disruption',
        'pivot', 'empowerment', 'alignment', 'catalyst', 'ownership',
        'transformation', 'excellence'
    ]
    assert buzzword in buzzwords

# Test that action item is grammatically valid and plausible
def test_action_item_plausibility():
    result = generate_standup_output()
    action_item = result['action_item']
    plausible_items = [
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
    assert action_item in plausible_items

# Test that passive-aggressive followup appears with 10% chance
def test_followup_probability():
    results = []
    for _ in range(1000):
        result = generate_standup_output()
        results.append(result['followup'] is not None)
    # Should be about 10% of results having a followup
    assert sum(results) / len(results) <= 0.11
    assert sum(results) / len(results) >= 0.09

# Test that emoji is present
def test_emoji_presence():
    result = generate_standup_output()
    assert result['emoji'] == '🚀'

# Test that output is valid JSON
def test_output_is_valid_json():
    result = generate_standup_output()
    json.dumps(result)
    # No error should occur

# Test that no duplicates in buzzword list (at least 10 unique)
def test_unique_buzzwords():
    buzzwords = [
        'synergy', 'velocity', 'agility', 'innovation', 'disruption',
        'pivot', 'empowerment', 'alignment', 'catalyst', 'ownership',
        'transformation', 'excellence'
    ]
    assert len(set(buzzwords)) == len(buzzwords)

# Test that followup is only present when generated
def test_followup_is_optional():
    result = generate_standup_output()
    if result['followup'] is not None:
        assert result['followup'] in [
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

# Test CLI argument parsing
def test_parse_args_valid():
    args = parse_args()
    assert args.buzzword is None
    assert args.action is None
    assert args.followup is None
    assert not args.dry_run

# Test invalid buzzword
def test_invalid_buzzword():
    with pytest.raises(SystemExit):
        args = parse_args()
        args.buzzword = 'nonsense'
        main()

# Test invalid action item
def test_invalid_action_item():
    with pytest.raises(SystemExit):
        args = parse_args()
        args.action = 'fake action'
        main()

# Test invalid followup
def test_invalid_followup():
    with pytest.raises(SystemExit):
        args = parse_args()
        args.followup = 'nonsense'
        main()

# Test dry-run output
def test_dry_run_output():
    args = parse_args()
    args.dry_run = True
    result = generate_standup_output()
    expected = {
        'emoji': '🚀',
        'buzzword': result['buzzword'],
        'action_item': result['action_item'],
        'followup': result['followup']
    }
    json.dumps(expected)
    # No error should occur

# Test that custom inputs override defaults
def test_custom_inputs_override():
    args = parse_args()
    args.buzzword = 'synergy'
    args.action = 'Optimize the KPIs for Q4'
    args.followup = '…or just let the data speak for itself'
    result = generate_standup_output()
    assert result['buzzword'] == 'synergy'
    assert result['action_item'] == 'Optimize the KPIs for Q4'
    assert result['followup'] == '…or just let the data speak for itself'

# Test that no silent failures occur
def test_no_silent_failure():
    args = parse_args()
    args.buzzword = 'nonsense'
    with pytest.raises(SystemExit):
        main()
