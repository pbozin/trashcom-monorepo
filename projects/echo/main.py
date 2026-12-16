def echo(input_text):
    if not isinstance(input_text, str):
        raise ValueError('Input must be a string')
    return input_text
