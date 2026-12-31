import random
import string
from typing import List

# List of common corporate jargon phrases and metaphors
JARGON_METAPHORS = [
    'synergy cascades',
    'workflow optimizations',
    'cross-functional alignment',
    'vertical integration',
    'operational throughput',
    'strategic pivot',
    'market saturation',
    'process friction',
    'digital transformation',
    'enterprise-grade scalability',
    'end-to-end pipeline',
    'real-time synchronization',
    'bounded context',
    'agile velocity',
    'KPI-driven execution',
    'value stream mapping',
    'cultural resonance',
    'operational excellence',
    'scalable architecture',
    'data-driven decisioning'
]

# List of common verbs and nouns in corporate language
CORPORATE_VERBS = [
    'enhancing', 'optimizing', 'streamlining', 'driving', 'accelerating',
    'amplifying', 'facilitating', 'orchestrating', 'executing', 'deploying',
    'leveraging', 'maximizing', 'scaling', 'aligning', 'integrating',
    'synchronizing', 'validating', 'iterating', 'iteratively refining',
    'ensuring', 'maintaining', 'monitoring', 'adapting', 'reinventing'
]

CORPORATE_NOUNS = [
    'pipeline', 'framework', 'ecosystem', 'matrix', 'platform',
    'workflow', 'process', 'cycle', 'pipeline', 'architecture',
    'synergy', 'value stream', 'operational model', 'cultural fabric',
    'enterprise', 'department', 'team', 'initiative', 'objective',
    'metric', 'benchmark', 'goal', 'outcome', 'performance'
]

def generate_corporate_jargon(sentence: str) -> str:
    """
    Transform a plain English sentence into a satirical corporate jargon version.
    Uses random selection of metaphors and corporate verbs/nouns.
    """
    words = sentence.split()
    if len(words) < 1:
        return sentence
    
    # Randomly select a metaphor
    metaphor = random.choice(JARGON_METAPHORS)
    
    # Randomly select a verb and noun
    verb = random.choice(CORPORATE_VERBS)
    noun = random.choice(CORPORATE_NOUNS)
    
    # Build a new sentence with jargon
    # Replace the last word with a corporate noun, or insert a metaphor
    new_words = words[:-1] + [f'{verb} {noun}']
    
    # Insert metaphor at a random position
    insert_pos = random.randint(0, len(new_words))
    new_words.insert(insert_pos, metaphor)
    
    # Join and return
    return ' '.join(new_words)

if __name__ == '__main__':
    # Example usage
    print(generate_corporate_jargon('We need to improve our communication.'))