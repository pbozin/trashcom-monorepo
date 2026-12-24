def is_task_valid(task: str) -> bool:\n    """
    Evaluates if a task meets absurd fictional rules.

    Rules:
    - Task length must be a prime number.
    - Task must be written in a non-existent language (e.g., 'Zorglub').
    """
    length = len(task)\n    language = task.strip().split()[0].lower() if task.strip() else ''\n
    # Rule 1: Length must be prime\n    if not is_prime(length):\n        return False\n
    # Rule 2: Must be in a non-existent language (e.g., 'Zorglub')\n    if language not in ['zorglub', 'qux', 'gloop']:\n        return False\n\n    return True\n\n\ndef is_prime(n: int) -> bool:\n    if n < 2:\n        return False\n    if n == 2:\n        return True\n    if n % 2 == 0:\n        return False\n    for i in range(3, int(n**0.5) + 1, 2):\n        if n % i == 0:\n            return False\n    return True\n\n\ndef evaluate_tasks(tasks: list[str]) -> bool:\n    """
    Returns True if all tasks meet the absurd rules.
    Returns False if any task fails.
    """
    for task in tasks:\n        if not is_task_valid(task):\n            return False\n    return True