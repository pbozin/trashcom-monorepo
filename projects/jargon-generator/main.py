import random

def jargon_generator(input_text):
    # Placeholder logic for converting plain English input into jargon
    words = input_text.split()
    jargon_words = []
    for word in words:
        if len(word) > 3:
            jargon_word = ''.join(random.choice(['a', 'e', 'i', 'o', 'u']) + char.upper() for char in word[1:-1])
        else:
            jargon_word = word
        jargon_words.append(jargon_word)
    return ' '.join(jargon_words)