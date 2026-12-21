def map_severity(input_string: str) -> str:
    input_string = input_string.strip().lower()
    if input_string == 'feature':
        return 'trivial'
    elif input_string == 'bug':
        return 'mildly concerning'
    else:
        return 'unknown'

if __name__ == '__main__':
    # Example usage
    print(map_severity('feature'))
    print(map_severity('bug'))
    print(map_severity('something else'))