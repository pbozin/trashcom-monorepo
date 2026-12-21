def generate_delay_sequence(input_text: str) -> list[str]:
    """
    Generate a sequence of escalating delays based on input text.
    Starts with minor rework, progresses to full project freeze.
    """
    if not input_text or not input_text.strip():
        return ["No input provided."]
    
    steps = [
        f"Minor rework: {input_text}",
        f"Moderate delay: Re-evaluate {input_text} in next sprint.",
        f"Major delay: Full freeze on {input_text} until review.",
        f"Full project freeze: All work on {input_text} suspended.",
    ]
    return steps


if __name__ == "__main__":
    example = "fix typo in comment"
    result = generate_delay_sequence(example)
    for step in result:
        print(step)