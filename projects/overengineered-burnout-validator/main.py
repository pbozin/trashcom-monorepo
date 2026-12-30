def validate_task_list(tasks: list[str]) -> bool:\n    """
    Validates a list of task strings against strict technical rules.

    Rules:
    - Each task must be at least 3 characters long.
    - Each task must contain at least one punctuation mark (., !, ?, ;, or ,).
    - The total number of tasks must be at least 1.
    """
    if not tasks:\n        return False\n    for task in tasks:\n        if len(task) < 3:\n            return False\n        if not any(c in task for c in [ '.', '!', '?', ';', ',']):\n            return False\n    return True