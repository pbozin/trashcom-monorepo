import re
import math


def calculate_jira_compliance_score(text: str) -> float:
    """
    Calculate Jira Compliance score (0-100) based on:
    - Action verbs (e.g., 'implement', 'evaluate', 'execute')
    - Passive voice (e.g., 'is being evaluated', 'was considered')
    - Vague terms (e.g., 'we might', 'could be', 'consider')
    Formula: 100 - (0.5 * action_verb_count + 0.3 * passive_voice_count + 0.2 * vague_term_count)
    """
    if not text or not text.strip():
        return 0.0

    # Normalize text
    text = text.lower().strip()
    words = text.split()
    sentence_count = len(re.findall(r'[.!?]+', text))
    word_count = len(words)

    # Count action verbs (common action verbs in enterprise language)
    action_verbs = [
        'implement', 'execute', 'evaluate', 'deploy', 'launch', 'adopt', 'integrate',
        'optimize', 'streamline', 'validate', 'resolve', 'address', 'enhance',
        'deliver', 'manage', 'monitor', 'review', 'update', 'refine', 'operate'
    ]
    action_verb_count = sum(1 for word in words if word in action_verbs)

    # Count passive voice (e.g., 'is being', 'was considered')
    passive_patterns = [
        r'is being', r'was being', r'is being evaluated', r'was considered',
        r'has been', r'had been', r'will be', r'is', r'was', r'has'
    ]
    passive_voice_count = sum(1 for pattern in passive_patterns if re.search(pattern, text))

    # Count vague terms (e.g., 'we might', 'could be', 'consider')
    vague_terms = [
        'we might', 'could be', 'consider', 'may', 'perhaps', 'it could', 'let us'
    ]
    vague_term_count = sum(1 for term in vague_terms if term in text.lower())

    # Apply formula
    score = 100.0 - (0.5 * action_verb_count + 0.3 * passive_voice_count + 0.2 * vague_term_count)
    return max(0.0, min(100.0, score))


def rewrite_with_enterprise_jargon(text: str) -> str:
    """
    Rewrite paragraph using enterprise jargon:
    - Use phrases like 'as a result', 'in alignment with', 'non-blocking'
    - Ensure every sentence contains at least one action verb
    - Avoid passive constructions
    """
    if not text or not text.strip():
        return ""

    # Normalize and split
    sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
    rewritten_sentences = []
    action_verbs = [
        'implement', 'execute', 'evaluate', 'deploy', 'launch', 'adopt', 'integrate',
        'optimize', 'streamline', 'validate', 'resolve', 'address', 'enhance',
        'deliver', 'manage', 'monitor', 'review', 'update', 'refine', 'operate'
    ]

    for sentence in sentences:
        # Check if sentence has an action verb
        has_action_verb = any(verb in sentence.lower() for verb in action_verbs)
        if not has_action_verb:
            # Inject an action verb and enterprise phrase
            new_sentence = f"As a result, the team will {action_verbs[0]} a new approach in alignment with strategic objectives."
            rewritten_sentences.append(new_sentence)
        else:
            # Add enterprise jargon if not already present
            if 'in alignment with' not in sentence.lower() and 'as a result' not in sentence.lower():
                new_sentence = re.sub(r'\b(\w+)(\s+)(\w+)',
                                     lambda m: f"in alignment with {m.group(1)} {m.group(2)}{m.group(3)}",
                                     sentence)
                rewritten_sentences.append(new_sentence)
            else:
                rewritten_sentences.append(sentence)

    # Join with proper punctuation
    result = ' '.join(rewritten_sentences)
    # Ensure no trailing punctuation
    result = re.sub(r'[.!?]+$', '', result)
    return result.strip()


def calculate_sprint_velocity(word_count: int, sentence_count: int) -> float:
    """
    Calculate Sprint Velocity as:
    (word_count / 100) * (sentence_count / 5)
    Must return a float between 0 and 100
    """
    if word_count <= 0 or sentence_count <= 0:
        return 0.0
    return (word_count / 100.0) * (sentence_count / 5.0)


def process_paragraph(text: str) -> dict:
    """
    Main function to process a paragraph and return:
    - Jira Compliance Score (0-100)
    - Rewritten version with enterprise jargon
    - Sprint Velocity (0-100)
    """
    if not text or not text.strip():
        return {
            'score': 0.0,
            'rewritten': '',
            'sprint_velocity': 0.0
        }

    # Extract metrics
    word_count = len(text.split())
    sentence_count = len(re.findall(r'[.!?]+', text))

    score = calculate_jira_compliance_score(text)
    rewritten = rewrite_with_enterprise_jargon(text)
    velocity = calculate_sprint_velocity(word_count, sentence_count)

    return {
        'score': round(score, 2),
        'rewritten': rewritten,
        'sprint_velocity': round(velocity, 2)
    }

# Example usage (for testing)
if __name__ == "__main__":
    examples = [
        "We might consider a new approach. It could be useful.",
        "The team will implement a solution.",
        "The project is being evaluated for feasibility. We may adjust timelines.",
        "A review is scheduled for next week. Consider expanding scope.",
        "Operations will monitor performance metrics. No action is required.",
        "Let us explore potential improvements. It might help in the long run.",
        "The system has been updated. All components are now operational.",
        "We will assess the impact. A decision will be made by end of week.",
    ]
    
    for example in examples:
        result = process_paragraph(example)
        print(f"Input: {example}\nResult: {result}\n---")