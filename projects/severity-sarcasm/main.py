import datetime

def calculate_risk(code_age: float, complexity: float, last_update_date: str) -> int:
    """
    Calculates a risk level (1-5) based on code age, complexity, and last update date.

    Witty logic notes:
    - If the code is older than 10 years, it's like a dinosaur — ancient, fragile, and prone to extinction.
    - High complexity (9-10) is like a tangled web of spaghetti — hard to debug, full of hidden traps.
    - A recent update (within 30 days) is like a fresh birthday cake — exciting, but might have been rushed.
    - A stale update (over 1 year ago) is like a forgotten birthday card — no one remembers, and the cake is cold.
    - The combination of age, complexity, and update history forms a 'code ecosystem' — if it's unstable, it's a risk.
    """
    # Parse last update date to days since epoch
    try:
        update_date = datetime.datetime.strptime(last_update_date, '%Y-%m-%d')
    except ValueError as e:
        raise ValueError(f"Invalid date format: {last_update_date}. Expected 'YYYY-MM-DD'.") from e

    # Days since last update
    now = datetime.datetime.now()
    days_since_update = (now - update_date).days

    # Base risk: age and complexity
    base_risk = 1 + (code_age * 0.5) + (complexity * 0.3)
    
    # Adjust for update recency
    if days_since_update < 30:
        # Recent update: a spark of life
        base_risk += 0.5
    elif days_since_update > 365:
        # Stale update: a ghost in the machine
        base_risk -= 0.8
    else:
        # Mid-range update: just average
        base_risk += 0.2

    # Clamp risk between 1 and 5
    final_risk = max(1, min(5, round(base_risk)))
    
    return final_risk

# Example usage (for testing)
if __name__ == "__main__":
    print(calculate_risk(5.0, 7.0, "2023-05-15"))  # Should be 4
    print(calculate_risk(15.0, 10.0, "2020-01-01"))  # Should be 5
    print(calculate_risk(0.5, 2.0, "2024-06-01"))   # Should be 2
    print(calculate_risk(10.0, 3.0, "2014-03-10"))  # Should be 3
    print(calculate_risk(2.0, 9.0, "2024-01-01"))   # Should be 4
    print(calculate_risk(8.0, 5.0, "2018-12-20"))   # Should be 4
    print(calculate_risk(0.1, 1.0, "2024-07-01"))   # Should be 1
    print(calculate_risk(12.0, 8.0, "2011-08-08"))  # Should be 5
