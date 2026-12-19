import argparse
import sys

JUSTIFICATIONS = [
    "I just needed a break from the void of productivity, so I made up a reason to justify this sprint.",
    "This sprint was justified by the fact that I didn't know what else to do, so I invented a purpose.",
    "I didn't have a real goal, so I created one out of pure absurdity and hope.",
    "The sprint was valid because I believed in the power of pretending to work.",
    "I justified it by saying I was building a bridge to nowhere, and it was worth the effort.",
    "This sprint was necessary because I had no other option but to invent a reason.",
    "I didn-\'t have a plan, so I made one up that sounded plausible in a dream.",
    "The justification is that I was chasing a ghost of progress, and it was still progress.",
    "I didn't know what I was doing, so I said I was doing something that felt right.",
    "This sprint was justified by the sheer volume of coffee I consumed and the silence I endured.",
    "I made up a reason because I was too tired to lie about being productive.",
    "The sprint was valid because I believed in the magic of justifying anything.",
    "I didn't have a vision, so I created one that sounded like it came from a dream.",
    "This effort was justified by the fact that I didn't know what else to do.",
    "I built a justification out of pure chaos and the will to keep going.",
]

def generate_justification(verbose=False):
    if verbose:
        return JUSTIFICATIONS[0]  # First one is the most verbose
    return JUSTIFICATIONS[1]  # Second one is the default

def main():
    parser = argparse.ArgumentParser(description='Generate a witty sprint justification.')
    parser.add_argument('--verbose', action='store_true', help='Output a longer, more verbose justification.')
    parser.add_argument('--quiet', action='store_true', help='Output a short, minimal justification (default).')
    parser.add_argument('--help', action='help', help='Show this help message and exit.')
    
    try:
        args = parser.parse_args()
        if args.verbose and args.quiet:
            print('ERROR: Cannot use both --verbose and --quiet.')
            sys.exit(1)
        
        if args.verbose:
            print(generate_justification(verbose=True))
        elif args.quiet:
            print(generate_justification(verbose=False))
        else:
            print(generate_justification(verbose=False))
    
    except SystemExit:
        sys.exit(1)
    except Exception as e:
        print(f'ERROR: Invalid input or unexpected error: {e}')
        sys.exit(1)

if __name__ == '__main__':
    main()