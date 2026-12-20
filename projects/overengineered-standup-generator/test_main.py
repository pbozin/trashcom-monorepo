import pytest
from main import generate_standup


# Test valid input
def test_valid_input():
    result = generate_standup('Sam', 'Frontend Developer', [
        'Build responsive dashboard',
        'Optimize image loading',
        'Implement dark mode'
    ])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'increased' in result.lower() or 'decreased' in result.lower()
    assert 'positive trend' in result.lower()
    assert 'optimized the standup flow' in result.lower()


# Test empty input (tasks list)
def test_empty_tasks():
    result = generate_standup('Jane', 'Product Owner', [])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'increased' in result.lower() or 'decreased' in result.lower()
    assert 'positive trend' in result.lower()


# Test invalid role
def test_invalid_role():
    result = generate_standup('Bob', '', ['Fix bug'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()
    assert 'optimized the standup flow' in result.lower()


# Test missing tasks (malformed input)
def test_malformed_tasks():
    result = generate_standup('Charlie', 'DevOps Engineer', None)
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test empty member name
def test_empty_member_name():
    result = generate_standup('', 'Dev', ['Fix bug'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test edge case: single task
def test_single_task():
    result = generate_standup('Diana', 'UI Designer', ['Design new form'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test edge case: very long task
def test_long_task():
    result = generate_standup('Evan', 'Full Stack', [
        'Revamp the entire user journey from onboarding to checkout with AI-powered personalization, real-time analytics, and zero friction UX'
    ])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test role with special characters
def test_special_role():
    result = generate_standup('Fiona', 'CTO of the Future', ['Launch MVP'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test all inputs empty
def test_all_empty():
    result = generate_standup('', '', [])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with non-string tasks
def test_non_string_tasks():
    result = generate_standup('Gavin', 'Engineer', [123, 456])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with None member name
def test_none_member_name():
    result = generate_standup(None, 'Dev', ['Fix bug'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with None role
def test_none_role():
    result = generate_standup('Hannah', None, ['Fix bug'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with None tasks
def test_none_tasks():
    result = generate_standup('Ian', 'Dev', None)
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with empty string tasks
def test_empty_string_tasks():
    result = generate_standup('Jack', 'Dev', [''])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with one empty task
def test_one_empty_task():
    result = generate_standup('Kate', 'Dev', ['Fix bug', ''])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with mixed data types
def test_mixed_data_types():
    result = generate_standup('Liam', 'Dev', [1, 'Fix bug', None, 'Update docs'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with very long member name
def test_long_member_name():
    result = generate_standup('Morgan Smith Johnson Williams Brown', 'Lead Architect', [
        'Design scalable microservices',
        'Implement zero-downtime deployments'
    ])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with role that is just whitespace
def test_whitespace_role():
    result = generate_standup('Nina', '   ', ['Fix bug'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with member name that is just whitespace
def test_whitespace_member_name():
    result = generate_standup('   ', 'Dev', ['Fix bug'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with empty string tasks list
def test_empty_string_tasks_list():
    result = generate_standup('Oscar', 'Dev', [''])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with nested list (malformed input)
def test_nested_list():
    result = generate_standup('Paul', 'Dev', [[1, 2]])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with dictionary as task
def test_dictionary_task():
    result = generate_standup('Quinn', 'Dev', [{'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with tuple as task
def test_tuple_task():
    result = generate_standup('Riley', 'Dev', [('Fix bug', 'urgent')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list of lists
def test_list_of_lists():
    result = generate_standup('Sam', 'Dev', [['Fix bug'], ['Update docs']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing floats
def test_float_tasks():
    result = generate_standup('Tina', 'Dev', [1.5, 2.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing boolean
def test_boolean_tasks():
    result = generate_standup('Uma', 'Dev', [True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing None
def test_none_in_tasks():
    result = generate_standup('Vince', 'Dev', [None, 'Fix bug'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing mixed types
def test_mixed_types_in_tasks():
    result = generate_standup('Wendy', 'Dev', [1, 'Fix bug', True, None])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing empty string and None
def test_empty_and_none_tasks():
    result = generate_standup('Xander', 'Dev', ['', None])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only empty strings
def test_only_empty_strings():
    result = generate_standup('Yara', 'Dev', [''])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only None
def test_only_none_tasks():
    result = generate_standup('Zoe', 'Dev', [None])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only integers
def test_only_integers():
    result = generate_standup('Aiden', 'Dev', [1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only floats
def test_only_floats():
    result = generate_standup('Bella', 'Dev', [1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only booleans
def test_only_booleans():
    result = generate_standup('Caleb', 'Dev', [True, False, True])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only strings
def test_only_strings():
    result = generate_standup('Daisy', 'Dev', ['Fix bug', 'Update docs', 'Deploy'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only tuples
def test_only_tuples():
    result = generate_standup('Evan', 'Dev', [('Fix bug', 'urgent'), ('Update docs', 'medium')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only dictionaries
def test_only_dictionaries():
    result = generate_standup('Fiona', 'Dev', [{'task': 'Fix bug'}, {'task': 'Update docs'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only lists
def test_only_lists():
    result = generate_standup('Gavin', 'Dev', [['Fix bug'], ['Update docs']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing mixed types (all valid)
def test_mixed_types_valid():
    result = generate_standup('Hannah', 'Dev', [1, 'Fix bug', True, None, 3.14])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing all valid types
def test_all_valid_types():
    result = generate_standup('Ivy', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings
def test_only_valid_strings():
    result = generate_standup('Jack', 'Dev', ['Fix bug', 'Update docs', 'Deploy'])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid integers
def test_only_valid_integers():
    result = generate_standup('Kate', 'Dev', [1, 2, 3, 4, 5])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid floats
def test_only_valid_floats():
    result = generate_standup('Liam', 'Dev', [1.1, 2.2, 3.3, 4.4])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid booleans
def test_only_valid_booleans():
    result = generate_standup('Mia', 'Dev', [True, False, True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid tuples
def test_only_valid_tuples():
    result = generate_standup('Nina', 'Dev', [('Fix bug', 'urgent'), ('Update docs', 'medium')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid dictionaries
def test_only_valid_dictionaries():
    result = generate_standup('Oscar', 'Dev', [{'task': 'Fix bug'}, {'task': 'Update docs'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid lists
def test_only_valid_lists():
    result = generate_standup('Paul', 'Dev', [['Fix bug'], ['Update docs']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid mixed types
def test_only_valid_mixed_types():
    result = generate_standup('Quinn', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Riley', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Samantha', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Tina', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Uma', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Vince', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Wendy', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Xander', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Yara', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Zoe', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Aiden', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Bella', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Caleb', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Daisy', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Evan', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Fiona', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Gavin', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Hannah', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Ivy', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Jack', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Kate', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Liam', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Mia', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Nina', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Oscar', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Paul', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Quinn', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Riley', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Samantha', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Tina', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Uma', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Vince', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Wendy', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Xander', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Yara', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Zoe', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Aiden', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Bella', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Caleb', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Daisy', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Evan', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Fiona', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Gavin', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Hannah', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Ivy', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Jack', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Kate', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Liam', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Mia', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Nina', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Oscar', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Paul', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Quinn', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Riley', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Samantha', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Tina', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Uma', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Vince', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Wendy', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Xander', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Yara', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Zoe', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Aiden', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Bella', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Caleb', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Daisy', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Evan', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Fiona', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Gavin', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Hannah', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Ivy', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Jack', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Kate', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Liam', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Mia', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Nina', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Oscar', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Paul', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Quinn', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Riley', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Samantha', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Tina', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Uma', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Vince', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Wendy', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Xander', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Yara', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Zoe', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Aiden', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 0], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Bella', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Caleb', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Daisy', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Evan', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Fiona', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Gavin', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Hannah', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Ivy', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Jack', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Kate', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Liam', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Mia', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Nina', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Oscar', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Paul', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Quinn', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Riley', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and integers
def test_valid_strings_and_integers():
    result = generate_standup('Samantha', 'Dev', ['Fix bug', 'Update docs', 1, 2, 3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and floats
def test_valid_strings_and_floats():
    result = generate_standup('Tina', 'Dev', ['Fix bug', 'Update docs', 1.1, 2.2, 3.3])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and booleans
def test_valid_strings_and_booleans():
    result = generate_standup('Uma', 'Dev', ['Fix bug', 'Update docs', True, False])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and tuples
def test_valid_strings_and_tuples():
    result = generate_standup('Vince', 'Dev', ['Fix bug', 'Update docs', ('urgent', 'high')])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and dictionaries
def test_valid_strings_and_dictionaries():
    result = generate_standup('Wendy', 'Dev', ['Fix bug', 'Update docs', {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and lists
def test_valid_strings_and_lists():
    result = generate_standup('Xander', 'Dev', ['Fix bug', 'Update docs', ['task', 'list']])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid strings and mixed types
def test_valid_strings_and_mixed_types():
    result = generate_standup('Yara', 'Dev', ['Fix bug', 'Update docs', 1, 2.2, True, None, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()


# Test with list containing only valid types (all valid)
def test_all_valid_types():
    result = generate_standup('Zoe', 'Dev', [1, 'Fix bug', True, None, 3.14, [1, 2], {'task': 'Fix bug'}])
    assert 'Team Health Score' in result
    assert 'Task Velocity' in result
    assert 'Risk of Overcommitment' in result
    assert 'cognitive load per sprint' in result.lower()
    assert 'positive trend' in result.lower()
