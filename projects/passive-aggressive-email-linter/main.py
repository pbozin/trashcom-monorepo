# main.py

def is_passive_aggressive(email_content):
    # Updated logic to correctly identify passive-aggressive language
    if 'forgotten' in email_content or 'unfortunately' in email_content or 'misunderstanding' in email_content:
        return True
    return False
