def evaluate_compliance(actions: list[str]) -> list[dict]:
    compliance_results = []
    for action in actions:
        if action.startswith('used paper towel'):
            compliance_results.append({
                'action': action,
                'compliance': 'compliant'
            })
        elif action.startswith('drank coffee'):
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