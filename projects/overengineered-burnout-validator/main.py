def validate_task_list(tasks: list[str]) -> bool:
    """
    Validates a list of task strings against strict technical rules.

    Rules:
    - Each task must be at least 3 characters long.
    - Each task must contain at least one punctuation mark (., !, ?, ;, or ,).
    - The total number of tasks must be at least 1.
    """
    if not tasks or len(tasks) == 0:
        return False
    
    for task in tasks:
        if len(task) < 