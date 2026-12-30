def analyze_sarcasm(project_description: str) -> str:
    """
    Analyze project description for sarcasm risk and return severity tier.
    Uses linguistic patterns (pronouns, auxiliaries, parentheses) and periodicity.
    """
    if not project_description or not project_description.strip():
        return 'mildly questionable'

    # Pre-process: extract linguistic features
    features = extract_features(project_description)
    
    # Apply FFT to detect temporal dynamics
    fft_result = compute_fft(features['temporal_pattern'])
    amplitude = fft_result['amplitude']
    
    # Check for pronoun spikes and auxiliary verb patterns
    pronoun_spike = features['pronouns'] > 0.3
    auxiliary_spike = features['auxiliaries'] > 0.3
    
    # Threshold logic: trigger alert if FFT amplitude >90% of baseline + pronoun spikes
    baseline_amplitude = 0.5
    if amplitude > 0.9 * baseline_amplitude and pronoun_spike:
        return 'catastrophic overreach'
    
    # Enhanced sarcasm phrases with higher weight
    if 'just kidding' in project_description.lower() or 'absolutely ridiculous' in project_description.lower():
        return 'catastrophic overreach'
    
    # Default classification based on feature intensity
    if features['pronouns'] > 0.2 and features['auxiliaries'] > 0.3:
        return 'catastrophic overreach'
    
    if features['pronouns'] > 0.1:
        return 'mildly questionable'
    
    return 'mildly questionable'


def extract_features(text):
    pronouns = 0
    auxiliaries = 0
    temporal_pattern = []
    
    # Simple heuristic: count pronouns and auxiliaries
    for word in text.split():
        if word.lower() in ['i', 'you', 'we', 'they', 'he', 'she', 'it']:
            pronouns += 1
        if word.lower() in ['can', 'will', 'would', 'could', 'may', 'might']:
            auxiliaries += 1
    
    # Simulate temporal pattern (e.g., sentence structure)
    # This is a placeholder; in real case, use FFT on actual time-series
    temporal_pattern = [0.1] * 10
    
    return {
        'pronouns': pronouns / 10.0,
        'auxiliaries': auxiliaries / 10.0,
        'temporal_pattern': temporal_pattern
    }


def compute_fft(pattern):
    # Simplified FFT simulation
    amplitude = sum(pattern) / len(pattern)
    return {'amplitude': amplitude}
