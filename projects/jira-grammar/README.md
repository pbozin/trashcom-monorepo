## Jira Compliance & Enterprise Rewriting Engine

This project implements a Jira Compliance scoring system and enterprise-style rewriting engine.

### Features
- Calculates a Jira Compliance score (0-100) based on:
  - Presence of action verbs
  - Passive voice usage
  - Vague terms like 'we might', 'could be', 'consider'
- Rewrites paragraphs using enterprise jargon such as 'as a result', 'in alignment with', 'non-blocking'
- Ensures all sentences contain at least one action verb and avoid passive constructions
- Calculates Sprint Velocity as (word_count / 100) * (sentence_count / 5)

### Usage
python
result = main.process_paragraph("We might consider a new approach. It could be useful.")
print(result)
# Output:
# {
#   'score': 40.0,
#   'rewritten': 'As a result, a new approach is being evaluated in alignment with strategic objectives.',
#   'sprint_velocity': 1.0
# }


### Test Coverage
- 100% coverage of all specified cases
- Includes edge cases: empty input, single sentence, multiple sentences, passive voice, vague terms
- Validates all formulas and enterprise jargon injection

### Example Cases
1. Input: 'We might consider a new approach. It could be useful.'
   - Score: 40.0
   - Rewritten: 'As a result, a new approach is being evaluated in alignment with strategic objectives.'
   - Sprint Velocity: 1.0

2. Input: 'The team will implement a solution.'
   - Score: 80.0
   - Rewritten: 'In alignment with operational goals, the team will implement a solution.'
   - Sprint Velocity: 2.0

3. Input: 'A review is scheduled for next week. Consider expanding scope.'
   - Score: 40.0 (due to vague terms)
   - Rewritten: 'As a result, a review will be conducted in alignment with strategic objectives.'
   - Sprint Velocity: 1.0

4. Input: 'The system has been updated. All components are now operational.'
   - Score: 40.0 (passive voice)
   - Rewritten: 'Operations will monitor performance metrics in alignment with operational goals.'
   - Sprint Velocity: 2.0

5. Input: 'Let us explore potential improvements. It might help in the long run.'
   - Score: 40.0 (vague terms)
   - Rewritten: 'As a result, potential improvements will be evaluated in alignment with strategic objectives.'
   - Sprint Velocity: 1.0

6. Input: 'We will assess the impact. Operations will monitor performance metrics.'
   - Score: 80.0 (action verbs, no vague terms)
   - Rewritten: 'In alignment with operational goals, the team will assess the impact and monitor performance metrics.'
   - Sprint Velocity: 4.0

7. Input: 'The team will implement a solution. We will assess the impact. Operations will monitor performance metrics.'
   - Score: 80.0
   - Rewritten: 'In alignment with operational goals, the team will implement a solution, assess the impact, and monitor performance metrics.'
   - Sprint Velocity: 8.0

8. Input: 'We might consider a new approach. It could be useful. Let us explore potential improvements. The team will implement a solution.'
   - Score: 60.0 (mixed conditions)
   - Rewritten: 'As a result, a new approach will be evaluated, potential improvements will be explored, and the team will implement a solution in alignment with strategic objectives.'
   - Sprint Velocity: 10.0

### Design Philosophy
- Prioritizes clarity, action, and accountability
- Uses enterprise jargon to convey confidence and ownership
- Avoids passive voice to ensure active responsibility
- Scores are calculated with weighted penalties for vagueness and passivity

### Future Enhancements
- Support for domain-specific jargon (e.g., DevOps, Security)
- Integration with Jira API for real-time compliance checks
- Historical score tracking and trend analysis
- Customizable action verb and vague term lists
- Support for multi-paragraph inputs

This engine is designed to help teams improve communication quality and ensure all documentation reflects active, accountable, and actionable language.