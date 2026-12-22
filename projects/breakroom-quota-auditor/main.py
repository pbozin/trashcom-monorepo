def evaluate_compliance(actions: list[str]) -> list[dict]:
    compliance_results = []
    for action in actions:
        if action.startswith('used paper towel'):
            compliance_results.append({
                'action': action,
                'compliance': 'compliant'
            })
        elif action.startswith('drank coffee'):
            # Assume coffee drinking takes 15 seconds or more to be flagged
            # This is a simplified rule; in real use, we'd need more context
            compliance_results.append({
                'action': action,
                'compliance': 'flagged'
            })
        else:
            compliance_results.append({
                'action': action,
                'compliance': 'compliant'
            })
    return compliance_results
