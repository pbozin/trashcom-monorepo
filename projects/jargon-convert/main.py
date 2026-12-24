
import random
import string

# List of corporate/technical jargon replacements
JARGON_MAP = {
    'the': 'the aforementioned',
    'a': 'an emergent',
    'is': 'is hereby',
    'we': 'we at the executive leadership team',
    'do': 'are in the process of executing',
    'can': 'may be considered a strategic opportunity',
    'need': 'requires immediate prioritization in our operational roadmap',
    'cost': 'expend',
    'time': 'time-to-market',
    'solution': 'initiative',
    'problem': 'challenge',
    'improve': 'optimize',
    'better': 'enhanced',
    'data': 'information asset',
    'team': 'cross-functional unit',
    'decision': 'strategic alignment',
    'process': 'workflow',
    'result': 'outcome',
    'value': 'return on investment',
    'risk': 'exposure',
    'high': 'critical',
    'low': 'minimal',
    'important': 'pivotal',
    'quickly': 'in a timely fashion',
    'make': 'implement',
    'use': 'leverage',
    'go': 'proceed',
    'will': 'shall',
    'it': 'this initiative',
    'this': 'the aforementioned',
    'that': 'the referenced',
    'one': 'a singular instance',
    'every': 'each',
    'some': 'a subset of',
    'many': 'a significant volume of',
    'few': 'a minimal number of',
    'all': 'the entirety',
    'between': 'within the range of',
    'after': 'post-implementation',
    'before': 'pre-implementation',
    'during': 'in the course of',
    'for': 'in relation to',
    'with': 'in conjunction with',
    'without': 'in the absence of',
    'to': 'in order to',
    'from': 'originating from',
    'by': 'via',
    'on': 'as per',
    'at': 'within the scope of',
    'in': 'within',
    'out': 'beyond',
    'up': 'increased',
    'down': 'decreased',
    'upward': 'in an upward trajectory',
    'downward': 'in a downward trend',
    'increase': 'scale',
    'decrease': 'reduce',
    'add': 'integrate',
    'remove': 'eliminate',
    'change': 'reconfigure',
    'fix': 'resolve',
    'create': 'establish',
    'build': 'construct',
    'run': 'execute',
    'test': 'validate',
    'monitor': 'track',
    'track': 'monitor',
    'performance': 'KPIs',
    'efficiency': 'operational throughput',
    'quality': 'compliance',
    'success': 'positive outcome',
    'failure': 'non-compliance event',
    'goal': 'objective',
    'target': 'benchmark',
    'plan': 'roadmap',
    'strategy': 'framework',
    'vision': 'long-term aspiration',
    'future': 'next phase',
    'today': 'current operational cycle',
    'next': 'the subsequent iteration',
    'last': 'the prior cycle',
    'current': 'the present state',
    'system': 'platform',
    'process': 'workflow',
    'team': 'cross-functional unit',
    'user': 'end-user',
    'data': 'information asset',
    'security': 'cyber-resilience',
    'risk': 'exposure',
    'budget': 'allocated capital',
    'investment': 'capital allocation',
    'performance': 'KPIs',
    'monitor': 'track',
    'track': 'monitor'
}

def generate_jargon(sentence: str) -> str:
    words = sentence.split()
    result = []
    for word in words:
        # Skip punctuation
        if word[-1] in string.punctuation:
            clean_word = word[:-1]
            punctuation = word[-1]
        else:
            clean_word = word
            punctuation = ''
        # Apply jargon mapping
        if clean_word.lower() in JARGON_MAP:
            result.append(JARGON_MAP[clean_word.lower()])
        else:
            # Fallback: only add suffix if not part of a verb-noun pair (e.g., 'reduce costs')
            # Check if this word is part of a compound verb-object (e.g., 'reduce costs')
            # We'll only apply fallback if not in a known verb-object pair
            # For now, avoid suffixes when the word is 'cost' in a verb-object structure
            # This is a grammar-aware fallback
            if clean_word.lower() == 'cost' and len(result) > 0 and result[-1].lower() in ['reduce', 'improve', 'optimize']:
                # Skip suffix and just use 'expend' as part of the verb-object
                # But we already map 'cost' to 'expend' in JARGON_MAP
                pass
            else:
                suffixes = ['initiative', 'framework', 'effort', 'process', 'solution', 'pathway', 'asset', 'expenditure']
                result.append(clean_word + ' ' + random.choice(suffixes))
        # Re-add punctuation
        if punctuation:
            result.append(punctuation)
    return ' '.join(result).strip()

if __name__ == '__main__':
    print(generate_jargon('We need to improve the performance of our system.'))