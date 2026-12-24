def is_task_valid(task: str) -> bool:
    """
    Evaluates if a task meets absurd fictional rules.

    Rules:
    - Task length must be a prime number.
    - Task must be written in a non-existent language (e.g., 'Zorglub').
    """
    length = len(task)
    language = task.strip().split()[0].lower() if task.strip() else ''

    # Rule 1: Length must be prime
    if not is_prime(length):
        return False

    # Rule 2: Must be in a non-existent language (e.g., 'Zorglub')
    if language not in ['zorglub', 'qux', 'gloop']:
        return False

    return True


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def evaluate_tasks(tasks: list[str]) -> bool:
    """
    Returns True if all tasks meet the absurd rules.
    Returns False if any task fails.
    """
    for task in tasks:
        if not is_task_valid(task):
            return False
    return True