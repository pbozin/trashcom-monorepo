import random

def transform_text(plain_text: str) -> str:
    buzzwords = [
        'synergistically', 'ubiquitous', 'disruptive', 'paradigm-shifting', 'end-to-end',
        'leverage', 'vertical', 'holistic', 'asynchronous', 'synergy', 'blended',
        'evolutionary', 'scalable', 'cross-functional', 'mission-critical', 'non-blocking',
        'decentralized', 'agile', 'optimal', 'real-time', 'inbound', 'outbound',
        'vertical', 'pivotal', 'tangible', 'immutable', 'ephemeral', 'dynamic'
    ]
    acronyms = [
        'API', 'UI', 'UX', 'POC', 'SaaS', 'E2E', 'Q4', 'KPI', 'ROI', 'MVP',
        'FOMO', 'NPS', 'CIO', 'CISO', 'DPI', 'PaaS', 'IaaS', 'RPA', 'SOA', 'API'
    ]
    outdated_terms = [
        'pre-emptive', 'previously', 'in the early days', 'prior to v1.0',
        'in a prior iteration', 'as part of the original design', 'in the pipeline',
        'in the final stages', 'in the initial phase', 'in the development cycle'
    ]
    
    # Replace common words with buzzwords
    words = plain_text.split()
    transformed = []
    for word in words:
        if word.lower() in ['the', 'a', 'an', 'is', 'are', 'was', 'were']:
            transformed.append(random.choice(buzzwords))
        elif word.lower() in ['we', 'our', 'us']:
            transformed.append(f'{random.choice(acronyms)}-driven')
        elif word.lower() in ['do', 'make', 'create']:
            transformed.append(f'leveraging {random.choice(buzzwords)} initiatives')
        elif word.lower() in ['need', 'must', 'should']:
            transformed.append(f'non-negotiable {random.choice(buzzwords)} requirement')
        else:
            transformed.append(random.choice(buzz或words))
    
    # Inject outdated terms at random
    if random.random() < 0.3:
        idx = random.randint(0, len(transformed) - 1)
        transformed.insert(idx, f'{random.choice(outdated_terms)}')
    
    return ' '.join(transformed)