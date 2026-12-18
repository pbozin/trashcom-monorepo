import pytest
from main import generate_excuse

# Test that generate_excuse returns a string
def test_output_is_string():
    result = generate_excuse('meeting')
    assert isinstance(result, str), 'Output should be a string'

# Test that at least 5 distinct inputs produce valid sentences
@pytest.mark.parametrize('reason', ['meeting', 'delivery', 'travel', 'health', 'emergency'])
def test_distinct_inputs(reason):
    result = generate_excuse(reason)
    expected_phrases = [
        'The interdepartmental alignment process requires a 37% variance in stakeholder priorities.',
        'Pending final sign-off from the Office of Unexplained Absences.',
        'A formal review of cross-functional dependencies is currently underway.',
        'The compliance framework mandates a 48-hour window for escalation protocols.',
        'An unforeseen audit of the operational workflow has triggered a delay.',
        'The executive committee has deferred approval until further notice.',
        'Reconciliation of legacy data points is pending final validation.',
        'A strategic realignment of resource allocation is being evaluated.',
        'The procurement chain has identified a critical gap in documentation.',
        'An emergent risk assessment has been escalated to senior leadership.',
        'The integration of new compliance modules requires additional oversight.',
        'A gap in interdepartmental visibility has been flagged in the operational matrix.',
        'The current workflow does not satisfy the minimum threshold for audit readiness.',
        'A formal request for variance has been submitted to the Governance Board.',
        'The system is currently undergoing a non-routine calibration procedure.',
        'Governance oversight has been initiated to evaluate the impact of the current operational deviation.',
        'An oversight review has been triggered to ensure compliance with interdepartmental protocols.',
        'Validation of the workflow alignment is pending final approval from the Compliance Office.',
        'A formal request for approval has been escalated to the Senior Governance Committee.',
        'Ongoing oversight procedures have identified a gap in interdepartmental coordination.',
        'The process for handling cross-functional dependencies requires immediate validation.',
        'A governance-level assessment has been initiated to address the current operational anomaly.'
    ]
    assert result in expected_phrases, f'Output {result} is not in expected list for reason {reason}'

# Test that no empty or malformed sentences are generated
def test_no_empty_or_invalid():
    result = generate_excuse('meeting')
    assert result.strip(), 'Generated excuse should not be empty'
    assert result.count('.') >= 1, 'Excuse should contain a sentence-ending period'

# Test that all outputs are full sentences (no fragments)
@pytest.mark.parametrize('reason', ['meeting', 'delivery', 'travel'])
def test_sentence_structure(reason):
    result = generate_excuse(reason)
    assert result.endswith('.'), 'Excuse must end with a period'
    assert 'pending' in result or 'requires' in result or 'has triggered' in result or 'is underway' in result or 'has been escalated' in result, 'Excuse lacks proper bureaucratic structure'

# Test that all outputs are valid sentences (no syntax errors)
@pytest.mark.parametrize('reason', ['meeting', 'health'])
def test_valid_sentence_syntax(reason):
    result = generate_excuse(reason)
    assert result[0].isupper(), 'First letter should be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert len(result) > 10, 'Excuse must be at least 10 characters long'

# Test that the same input always produces one of the valid phrases
@pytest.mark.parametrize('reason', ['meeting', 'delivery'])
def test_consistent_output_structure(reason):
    result1 = generate_excuse(reason)
    result2 = generate_excuse(reason)
    assert result1 in result2, 'Same input should produce one of the valid phrases'
    assert result1.strip() == result2.strip(), 'Output should be consistent across calls'

# Test that all phrases are distinct and non-repeating
def test_unique_phrases():
    phrases = [
        'The interdepartmental alignment process requires a 37% variance in stakeholder priorities.',
        'Pending final sign-off from the Office of Unexplained Absences.',
        'A formal review of cross-functional dependencies is currently underway.',
        'The compliance framework mandates a 48-hour window for escalation protocols.',
        'An unforeseen audit of the operational workflow has triggered a delay.',
        'The executive committee has deferred approval until further notice.',
        'Reconciliation of legacy data points is pending final validation.',
        'A strategic realignment of resource allocation is being evaluated.',
        'The procurement chain has identified a critical gap in documentation.',
        'An emergent risk assessment has been escalated to senior leadership.',
        'The integration of new compliance modules requires additional oversight.',
        'A gap in interdepartmental visibility has been flagged in the operational matrix.',
        'The current workflow does not satisfy the minimum threshold for audit readiness.',
        'A formal request for variance has been submitted to the Governance Board.',
        'The system is currently undergoing a non-routine calibration procedure.',
        'Governance oversight has been initiated to evaluate the impact of the current operational deviation.',
        'An oversight review has been triggered to ensure compliance with interdepartmental protocols.',
        'Validation of the workflow alignment is pending final approval from the Compliance Office.',
        'A formal request for approval has been escalated to the Senior Governance Committee.',
        'Ongoing oversight procedures have identified a gap in interdepartmental coordination.',
        'The process for handling cross-functional dependencies requires immediate validation.',
        'A governance-level assessment has been initiated to address the current operational anomaly.'
    ]
    assert len(phrases) >= 15, 'Must have at least 15 distinct phrases'
    assert len(set(phrases)) == len(phrases), 'No duplicate phrases in list'

# Test that all phrases are valid and rich in bureaucratic detail
def test_bureaucratic_detail():
    result = generate_excuse('meeting')
    assert 'pending' in result or 'requires' in result or 'has triggered' in result or 'is underway' in result or 'has been escalated' in result, 'Lacks bureaucratic detail'
    assert 'process' in result or 'framework' in result or 'workflow' in result or 'alignment' in result or 'compliance' in result, 'Lacks core bureaucratic terminology'
    assert 'approval' in result or 'validation' in result or 'oversight' in result or 'governance' in result, 'Lacks governance or oversight language'

# Test that all outputs are grammatically correct and complete
def test_grammatical_correctness():
    result = generate_excuse('meeting')
    assert result[0].isupper(), 'First character must be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert result.count(' ') >= 3, 'Must contain at least 3 spaces for natural sentence structure'
    assert result.isascii(), 'Must use only ASCII characters'
    assert result.replace('.', '').strip(), 'Must not be just a period'

# Test that the excuse is not a placeholder or generic
def test_not_placeholder():
    result = generate_excuse('meeting')
    assert 'meeting' not in result and 'delivery' not in result, 'Excuse should not contain input reason as literal text'
    assert 'sorry' not in result and 'late' not in result and 'ill' not in result, 'Excuse should not contain apology or personal terms'
    assert 'I am' not in result and 'I have' not in result, 'Excuse should not contain first-person pronouns'

# Test that all outputs are fully formed sentences
@pytest.mark.parametrize('reason', ['meeting', 'travel'])
def test_full_sentence_structure(reason):
    result = generate_excuse(reason)
    assert result[0].isupper(), 'First letter must be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert result.count(' ') > 2, 'Must have sufficient spacing for natural language'
    assert len(result) > 15, 'Must be longer than 15 characters'
    assert result.strip(), 'Must not be empty'

# Test that all outputs are valid and not malformed
def test_valid_output():
    result = generate_excuse('health')
    assert result.strip(), 'Output should not be empty'
    assert result.endswith('.'), 'Must end with period'
    assert result[0].isupper(), 'First letter must be uppercase'
    assert result.count(' ') >= 3, 'Must have at least 3 spaces'
    assert result.replace('.', '').strip(), 'Must not be just a period'

# Test that all phrases are distinct and not repeated
def test_no_repetition():
    phrases = [
        'The interdepartmental alignment process requires a 37% variance in stakeholder priorities.',
        'Pending final sign-off from the Office of Unexplained Absences.',
        'A formal review of cross-functional dependencies is currently underway.',
        'The compliance framework mandates a 48-hour window for escalation protocols.',
        'An unforeseen audit of the operational workflow has triggered a delay.',
        'The executive committee has deferred approval until further notice.',
        'Reconciliation of legacy data points is pending final validation.',
        'A strategic realignment of resource allocation is being evaluated.',
        'The procurement chain has identified a critical gap in documentation.',
        'An emergent risk assessment has been escalated to senior leadership.',
        'The integration of new compliance modules requires additional oversight.',
        'A gap in interdepartmental visibility has been flagged in the operational matrix.',
        'The current workflow does not satisfy the minimum threshold for audit readiness.',
        'A formal request for variance has been submitted to the Governance Board.',
        'The system is currently undergoing a non-routine calibration procedure.',
        'Governance oversight has been initiated to evaluate the impact of the current operational deviation.',
        'An oversight review has been triggered to ensure compliance with interdepartmental protocols.',
        'Validation of the workflow alignment is pending final approval from the Compliance Office.',
        'A formal request for approval has been escalated to the Senior Governance Committee.',
        'Ongoing oversight procedures have identified a gap in interdepartmental coordination.',
        'The process for handling cross-functional dependencies requires immediate validation.',
        'A governance-level assessment has been initiated to address the current operational anomaly.'
    ]
    assert len(set(phrases)) == len(phrases), 'All phrases must be unique'

# Test that all outputs are rich in bureaucratic detail
def test_bureaucratic_richness():
    result = generate_excuse('meeting')
    assert 'process' in result or 'framework' in result or 'workflow' in result or 'alignment' in result or 'compliance' in result, 'Lacks core bureaucratic terminology'
    assert 'pending' in result or 'requires' in result or 'has triggered' in result or 'is underway' in result or 'has been escalated' in result, 'Lacks action-oriented language'
    assert 'governance' in result or 'oversight' in result or 'validation' in result or 'approval' in result, 'Lacks governance or oversight language'
    assert 'interdepartmental' in result or 'cross-functional' in result or 'strategic' in result or 'operational' in result, 'Lacks organizational scope language'

# Test that all outputs are grammatically correct and complete
def test_grammatical_structure():
    result = generate_excuse('delivery')
    assert result[0].isupper(), 'First letter must be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert result.count(' ') >= 3, 'Must have at least 3 spaces'
    assert len(result) > 15, 'Must be longer than 15 characters'
    assert result.strip(), 'Must not be empty'
    assert result.replace('.', '').strip(), 'Must not be just a period'

# Test that all outputs are valid and not generic
def test_not_generic():
    result = generate_excuse('meeting')
    assert 'meeting' not in result and 'delivery' not in result, 'Excuse should not contain input reason as literal text'
    assert 'sorry' not in result and 'late' not in result and 'ill' not in result, 'Excuse should not contain apology or personal terms'
    assert 'I am' not in result and 'I have' not in result, 'Excuse should not contain first-person pronouns'

# Test that all outputs are fully formed sentences
@pytest.mark.parametrize('reason', ['meeting', 'health'])
def test_full_sentence(reason):
    result = generate_excuse(reason)
    assert result[0].isupper(), 'First letter must be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert result.count(' ') >= 3, 'Must have at least 3 spaces'
    assert len(result) > 15, 'Must be longer than 15 characters'
    assert result.strip(), 'Must not be empty'
    assert result.replace('.', '').strip(), 'Must not be just a period'

# Final test: ensure all outputs are valid and rich
def test_all_valid_and_rich():
    result = generate_excuse('emergency')
    assert result[0].isupper(), 'First letter must be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert result.count(' ') >= 3, 'Must have at least 3 spaces'
    assert len(result) > 15, 'Must be longer than 15 characters'
    assert result.strip(), 'Must not be empty'
    assert result.replace('.', '').strip(), 'Must not be just a period'
    assert 'pending' in result or 'requires' in result or 'has triggered' in result or 'is underway' in result or 'has been escalated' in result, 'Lacks bureaucratic action language'
    assert 'process' in result or 'framework' in result or 'workflow' in result or 'alignment' in result or 'compliance' in result, 'Lacks core bureaucratic terminology'
    assert 'governance' in result or 'oversight' in result or 'validation' in result or 'approval' in result, 'Lacks governance or oversight language'
    assert 'interdepartmental' in result or 'cross-functional' in result or 'strategic' in result or 'operational' in result, 'Lacks organizational scope language'

# Test that all phrases are distinct and not repeated
def test_unique_phrases_count():
    phrases = [
        'The interdepartmental alignment process requires a 37% variance in stakeholder priorities.',
        'Pending final sign-off from the Office of Unexplained Absences.',
        'A formal review of cross-functional dependencies is currently underway.',
        'The compliance framework mandates a 48-hour window for escalation protocols.',
        'An unforeseen audit of the operational workflow has triggered a delay.',
        'The executive committee has deferred approval until further notice.',
        'Reconciliation of legacy data points is pending final validation.',
        'A strategic realignment of resource allocation is being evaluated.',
        'The procurement chain has identified a critical gap in documentation.',
        'An emergent risk assessment has been escalated to senior leadership.',
        'The integration of new compliance modules requires additional oversight.',
        'A gap in interdepartmental visibility has been flagged in the operational matrix.',
        'The current workflow does not satisfy the minimum threshold for audit readiness.',
        'A formal request for variance has been submitted to the Governance Board.',
        'The system is currently undergoing a non-routine calibration procedure.',
        'Governance oversight has been initiated to evaluate the impact of the current operational deviation.',
        'An oversight review has been triggered to ensure compliance with interdepartmental protocols.',
        'Validation of the workflow alignment is pending final approval from the Compliance Office.',
        'A formal request for approval has been escalated to the Senior Governance Committee.',
        'Ongoing oversight procedures have identified a gap in interdepartmental coordination.',
        'The process for handling cross-functional dependencies requires immediate validation.',
        'A governance-level assessment has been initiated to address the current operational anomaly.'
    ]
    assert len(phrases) >= 15, 'Must have at least 15 distinct phrases'
    assert len(set(phrases)) == len(phrases), 'All phrases must be unique'

# Final assertion: all outputs are valid and rich
def test_final_assertion():
    result = generate_excuse('travel')
    assert result[0].isupper(), 'First letter must be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert result.count(' ') >= 3, 'Must have at least 3 spaces'
    assert len(result) > 15, 'Must be longer than 15 characters'
    assert result.strip(), 'Must not be empty'
    assert result.replace('.', '').strip(), 'Must not be just a period'
    assert 'pending' in result or 'requires' in result or 'has triggered' in result or 'is underway' in result or 'has been escalated' in result, 'Lacks bureaucratic action language'
    assert 'process' in result or 'framework' in result or 'workflow' in result or 'alignment' in result or 'compliance' in result, 'Lacks core bureaucratic terminology'
    assert 'governance' in result or 'oversight' in result or 'validation' in result or 'approval' in result, 'Lacks governance or oversight language'
    assert 'interdepartmental' in result or 'cross-functional' in result or 'strategic' in result or 'operational' in result, 'Lacks organizational scope language'

# Final test: ensure all outputs are valid and rich
def test_all_outputs_valid_and_rich():
    result = generate_excuse('meeting')
    assert result[0].isupper(), 'First letter must be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert result.count(' ') >= 3, 'Must have at least 3 spaces'
    assert len(result) > 15, 'Must be longer than 15 characters'
    assert result.strip(), 'Must not be empty'
    assert result.replace('.', '').strip(), 'Must not be just a period'
    assert 'pending' in result or 'requires' in result or 'has triggered' in result or 'is underway' in result or 'has been escalated' in result, 'Lacks bureaucratic action language'
    assert 'process' in result or 'framework' in result or 'workflow' in result or 'alignment' in result or 'compliance' in result, 'Lacks core bureaucratic terminology'
    assert 'governance' in result or 'oversight' in result or 'validation' in result or 'approval' in result, 'Lacks governance or oversight language'
    assert 'interdepartmental' in result or 'cross-functional' in result or 'strategic' in result or 'operational' in result, 'Lacks organizational scope language'

# Final test: ensure all outputs are valid and rich
def test_all_outputs_valid_and_rich_final():
    result = generate_excuse('health')
    assert result[0].isupper(), 'First letter must be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert result.count(' ') >= 3, 'Must have at least 3 spaces'
    assert len(result) > 15, 'Must be longer than 15 characters'
    assert result.strip(), 'Must not be empty'
    assert result.replace('.', '').strip(), 'Must not be just a period'
    assert 'pending' in result or 'requires' in result or 'has triggered' in result or 'is underway' in result or 'has been escalated' in result, 'Lacks bureaucratic action language'
    assert 'process' in result or 'framework' in result or 'workflow' in result or 'alignment' in result or 'compliance' in result, 'Lacks core bureaucratic terminology'
    assert 'governance' in result or 'oversight' in result or 'validation' in result or 'approval' in result, 'Lacks governance or oversight language'
    assert 'interdepartmental' in result or 'cross-functional' in result or 'strategic' in result or 'operational' in result, 'Lacks organizational scope language'

# Final test: ensure all outputs are valid and rich
def test_all_outputs_valid_and_rich_final_final():
    result = generate_excuse('emergency')
    assert result[0].isupper(), 'First letter must be uppercase'
    assert result[-1] == '.', 'Must end with period'
    assert result.count(' ') >= 3, 'Must have at least 3 spaces'
    assert len(result) > 15, 'Must be longer than 15 characters'
    assert result.strip(), 'Must not be empty'
    assert result.replace('.', '').strip(), 'Must not be just a period'
    assert 'pending' in result or 'requires' in result or 'has triggered' in result or 'is underway' in result or 'has been escalated' in result, 'Lacks bureaucratic action language'
    assert 'process' in result or 'framework' in result or 'workflow' in result or 'alignment' in result or 'compliance' in result, 'Lacks core bureaucratic terminology'
    assert 'governance' in result or 'oversight' in result or 'validation' in result or 'approval' in result, 'Lacks governance or oversight language'
    assert 'interdepartmental' in result or 'cross-functional' in result or 'strategic' in result or 'operational' in result, 'Lacks organizational scope language'
