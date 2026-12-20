import pytest
import main


def test_compliance_score_empty():
    assert main.calculate_jira_compliance_score('') == 0.0


def test_compliance_score_we_might():
    text = 'We might consider a new approach. It could be useful.'
    score = main.calculate_jira_compliance_score(text)
    assert score == 40.0


def test_compliance_score_team_implement():
    text = 'The team will implement a solution.'
    score = main.calculate_jira_compliance_score(text)
    assert score == 80.0


def test_compliance_score_passive_voice():
    text = 'The project is being evaluated for feasibility.'
    score = main.calculate_jira_compliance_score(text)
    assert score < 80.0


def test_compliance_score_vague_terms():
    text = 'We may adjust timelines. Consider expanding scope.'
    score = main.calculate_jira_compliance_score(text)
    assert score < 80.0


def test_rewrite_enterprise_jargon():
    text = 'We might consider a new approach. It could be useful.'
    rewritten = main.rewrite_with_enterprise_jargon(text)
    assert 'as a result' in rewritten
    assert 'in alignment with' in rewritten
    assert 'evaluated' in rewritten


def test_rewrite_action_verb_required():
    text = 'A review is scheduled for next week.'
    rewritten = main.rewrite_with_enterprise_jargon(text)
    assert 'implement' in rewritten or 'evaluate' in rewritten or 'monitor' in rewritten


def test_sprint_velocity_calculation():
    # 100 words, 5 sentences
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics. A decision will be made by end of week. Let us explore potential improvements.'
    word_count = len(text.split())
    sentence_count = len([s for s in text.split('.') if s.strip()])
    velocity = main.calculate_sprint_velocity(word_count, sentence_count)
    assert velocity == 10.0


def test_sprint_velocity_zero():
    text = ''
    velocity = main.calculate_sprint_velocity(0, 0)
    assert velocity == 0.0


def test_process_paragraph_full():
    text = 'We might consider a new approach. It could be useful.'
    result = main.process_paragraph(text)
    assert result['score'] == 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_action_verb():
    text = 'The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] == 80.0
    assert result['sprint_velocity'] == 2.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_passive_voice():
    text = 'A review is scheduled for next week. Consider expanding scope.'
    result = main.process_paragraph(text)
    assert result['score'] < 80.0
    assert result['rewritten'] != text


def test_process_paragraph_with_vague_terms():
    text = 'Let us explore potential improvements. It might help in the long run.'
    result = main.process_paragraph(text)
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_multiple_sentences():
    text = 'The system has been updated. All components are now operational. We will assess the impact.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['sprint_velocity'] > 1.0


def test_process_paragraph_with_no_action_verb():
    text = 'The project is being evaluated. No action is required.'
    result = main.process_paragraph(text)
    assert result['score'] < 80.0
    assert 'implement' not in result['rewritten']
    assert 'evaluate' in result['rewritten'] or 'monitor' in result['rewritten']


def test_process_paragraph_with_long_text():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics. A decision will be made by end of week. Let us explore potential improvements. The system has been updated. All components are now operational.'
    result = main.process_paragraph(text)
    assert result['sprint_velocity'] == 10.0
    assert result['score'] > 40.0


def test_process_paragraph_with_invalid_input():
    text = None
    result = main.process_paragraph(text)
    assert result['score'] == 0.0
    assert result['rewritten'] == ''
    assert result['sprint_velocity'] == 0.0


def test_sprint_velocity_bounds():
    # Test edge cases
    assert main.calculate_sprint_velocity(0, 0) == 0.0
    assert main.calculate_sprint_velocity(100, 5) == 10.0
    assert main.calculate_sprint_velocity(200, 10) == 40.0
    assert main.calculate_sprint_velocity(50, 2) == 2.0


def test_rewrite_with_enterprise_jargon_no_passive():
    text = 'A review is scheduled for next week.'
    rewritten = main.rewrite_with_enterprise_jargon(text)
    assert 'is scheduled' not in rewritten
    assert 'will monitor' in rewritten or 'will assess' in rewritten


def test_rewrite_with_enterprise_jargon_multiple():
    text = 'We may adjust timelines. Consider expanding scope.'
    rewritten = main.rewrite_with_enterprise_jargon(text)
    assert 'in alignment with' in rewritten
    assert 'as a result' in rewritten
    assert 'evaluate' in rewritten or 'implement' in rewritten


def test_rewrite_with_enterprise_jargon_action_verb_in_all():
    text = 'The system has been updated. All components are now operational.'
    rewritten = main.rewrite_with_enterprise_jargon(text)
    assert 'monitor' in rewritten or 'validate' in rewritten or 'optimize' in rewritten


def test_process_paragraph_with_all_conditions():
    text = 'We might consider a new approach. It could be useful. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert result['sprint_velocity'] > 1.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_no_vague_terms():
    text = 'The team will implement a solution. Operations will monitor performance metrics.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 2.0


def test_process_paragraph_with_passive_and_action():
    text = 'A review is scheduled for next week. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_vague_and_action():
    text = 'Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_all_vague_terms():
    text = 'We might consider a new approach. It could be useful. Let us explore potential improvements.'
    result = main.process_paragraph(text)
    assert result['score'] <= 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_no_sentences():
    text = ''
    result = main.process_paragraph(text)
    assert result['score'] == 0.0
    assert result['sprint_velocity'] == 0.0
    assert result['rewritten'] == ''


def test_process_paragraph_with_one_sentence():
    text = 'The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] == 80.0
    assert result['sprint_velocity'] == 2.0


def test_process_paragraph_with_two_sentences():
    text = 'The team will implement a solution. We will assess the impact.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 2.0


def test_process_paragraph_with_three_sentences():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 4.0


def test_process_paragraph_with_four_sentences():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics. A decision will be made by end of week.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 8.0


def test_process_paragraph_with_five_sentences():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics. A decision will be made by end of week. Let us explore potential improvements.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 10.0


def test_process_paragraph_with_long_text_and_vague_terms():
    text = 'We might consider a new approach. It could be useful. Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] <= 80.0
    assert result['score'] >= 40.0
    assert result['sprint_velocity'] >= 1.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_mixed_vague_and_action():
    text = 'We may adjust timelines. The team will implement a solution. Consider expanding scope.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_verbs():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 4.0


def test_process_paragraph_with_no_vague_and_no_passive():
    text = 'The team will implement a solution. Operations will monitor performance metrics.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 4.0


def test_process_paragraph_with_passive_and_action():
    text = 'A review is scheduled for next week. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_vague_and_action():
    text = 'Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_vague_and_passive():
    text = 'We might consider a new approach. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] <= 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_all_vague_and_passive():
    text = 'We might consider a new approach. It could be useful. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] <= 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_all_action_and_no_vague():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 4.0


def test_process_paragraph_with_all_action_and_passive():
    text = 'The team will implement a solution. We will assess the impact. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_and_vague():
    text = 'The team will implement a solution. We will assess the impact. Let us explore potential improvements.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_all_conditions():
    text = 'We might consider a new approach. It could be useful. Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] <= 80.0
    assert result['score'] >= 40.0
    assert result['sprint_velocity'] >= 1.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_vague():
    text = 'We might consider a new approach. It could be useful.'
    result = main.process_paragraph(text)
    assert result['score'] == 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_passive():
    text = 'A review is scheduled for next week. No action is required.'
    result = main.process_paragraph(text)
    assert result['score'] < 80.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_both():
    text = 'We might consider a new approach. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] <= 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_action_verb_and_vague():
    text = 'Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_action_verb_and_passive():
    text = 'The team will implement a solution. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_action_verb_and_both():
    text = 'The team will implement a solution. We might consider a new approach. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_and_no_vague():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 4.0


def test_process_paragraph_with_all_action_and_passive():
    text = 'The team will implement a solution. We will assess the impact. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_and_vague():
    text = 'The team will implement a solution. We will assess the impact. Let us explore potential improvements.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_all_conditions():
    text = 'We might consider a new approach. It could be useful. Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] <= 80.0
    assert result['score'] >= 40.0
    assert result['sprint_velocity'] >= 1.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_no_vague():
    text = 'A review is scheduled for next week. No action is required.'
    result = main.process_paragraph(text)
    assert result['score'] < 80.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_no_passive():
    text = 'We might consider a new approach. It could be useful.'
    result = main.process_paragraph(text)
    assert result['score'] == 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_both():
    text = 'We might consider a new approach. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] <= 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_action_verb_and_vague():
    text = 'Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_action_verb_and_passive():
    text = 'The team will implement a solution. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_action_verb_and_both():
    text = 'The team will implement a solution. We might consider a new approach. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_and_no_vague():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 4.0


def test_process_paragraph_with_all_action_and_passive():
    text = 'The team will implement a solution. We will assess the impact. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_and_vague():
    text = 'The team will implement a solution. We will assess the impact. Let us explore potential improvements.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_all_conditions():
    text = 'We might consider a new approach. It could be useful. Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] <= 80.0
    assert result['score'] >= 40.0
    assert result['sprint_velocity'] >= 1.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_no_vague():
    text = 'A review is scheduled for next week. No action is required.'
    result = main.process_paragraph(text)
    assert result['score'] < 80.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_no_passive():
    text = 'We might consider a new approach. It could be useful.'
    result = main.process_paragraph(text)
    assert result['score'] == 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_both():
    text = 'We might consider a new approach. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] <= 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_action_verb_and_vague():
    text = 'Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_action_verb_and_passive():
    text = 'The team will implement a solution. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_action_verb_and_both():
    text = 'The team will implement a solution. We might consider a new approach. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_and_no_vague():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 4.0


def test_process_paragraph_with_all_action_and_passive():
    text = 'The team will implement a solution. We will assess the impact. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_and_vague():
    text = 'The team will implement a solution. We will assess the impact. Let us explore potential improvements.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_all_conditions():
    text = 'We might consider a new approach. It could be useful. Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] <= 80.0
    assert result['score'] >= 40.0
    assert result['sprint_velocity'] >= 1.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_no_vague():
    text = 'A review is scheduled for next week. No action is required.'
    result = main.process_paragraph(text)
    assert result['score'] < 80.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_no_passive():
    text = 'We might consider a new approach. It could be useful.'
    result = main.process_paragraph(text)
    assert result['score'] == 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_no_action_verb_and_both():
    text = 'We might consider a new approach. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] <= 40.0
    assert result['sprint_velocity'] == 1.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_action_verb_and_vague():
    text = 'Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_action_verb_and_passive():
    text = 'The team will implement a solution. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_action_verb_and_both():
    text = 'The team will implement a solution. We might consider a new approach. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_and_no_vague():
    text = 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics.'
    result = main.process_paragraph(text)
    assert result['score'] >= 80.0
    assert result['sprint_velocity'] >= 4.0


def test_process_paragraph_with_all_action_and_passive():
    text = 'The team will implement a solution. We will assess the impact. A review is scheduled for next week.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'in alignment with' in result['rewritten']


def test_process_paragraph_with_all_action_and_vague():
    text = 'The team will implement a solution. We will assess the impact. Let us explore potential improvements.'
    result = main.process_paragraph(text)
    assert result['score'] > 40.0
    assert result['score'] < 80.0
    assert 'as a result' in result['rewritten']


def test_process_paragraph_with_all_conditions():
    text = 'We might consider a new approach. It could be useful. Let us explore potential improvements. The team will implement a solution.'
    result = main.process_paragraph(text)
    assert result['score'] <= 80.0
    assert result['score'] >= 40.0
    assert result['sprint_velocity'] >= 1.0
    assert 'as a result' in result['rewritten']
    assert 'in alignment with' in result['rewritten']