def assess_sarcasm_risk(change_description: str) -> str:
    description = change_description.strip().lower()

    # Rule 1: If it's a typo fix, it's trivial
    if 'typo' in description or 'fix' in description and 'error' not in description:
        return 'Tier 1: Absolutely fine, no one will notice'

    # Rule 2: If it's a bug fix in a non-critical area, still low risk
    if 'bug' in description and 'critical' not in description and 'login' not in description and 'auth' not in description:
        return 'Tier 1: Absolutely fine, no one will notice'

    # Rule 3: If it's about a feature addition, medium risk
    if 'adding' in description or 'new feature' in description or 'feature' in description:
        return 'Tier 2: This is a big deal, but not catastrophic'

    # Rule 4: If it's about core authentication or critical logic, high risk
    if 'changing' in description and ('core' in description or 'authentication' in description or 'auth' in description):
        return 'Tier 3: This will cause chaos in the universe'

    # Default fallback for any other case
    return 'Tier 1: Absolutely fine, no one will notice'