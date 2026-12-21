def assess_sarcasm_risk(change_description: str) -> str:
    description = change_description.strip().lower()
    
    # Rule 1: If it's a typo fix, it's trivial
    if 'typo' in description or 'fix' in description and 'error' not in description:
        return 'Tier 1: Absolutely fine, no one will notice'
    
    # Rule 2: If it's a bug fix in a non-critical area, still low risk
    if 'bug' in description and 'critical' not in description and 'login' not in description and 'auth' not in description:
        return 'Tier 1: Absolutely fine, no one will notice'
    
    # Rule 