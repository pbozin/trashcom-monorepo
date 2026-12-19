import argparse
import sys

JUSTIFICATIONS = {
    'verbose': 'This sprint was justified by the fact that I didn’t know what else to do, so I invented a purpose. The universe was silent, the team was scattered, and I had to make something real—so I built a justification that felt like a poem, written in the language of urgency and absurdity. I didn’t know if it would work, but I knew it would be honest. And honesty, in the face of nothing, is the most powerful tool we have.',
    'quiet': 'This sprint was justified by the fact that I didn’t know what else to do, so I invented a purpose.',
    'minimal': 'Justified. No explanation needed.',
    'absurd': 'I justified this sprint by claiming the moon was made of cheese and the team was allergic to logic.',
    'dramatic': 'In a world of silence, I screamed into the void and said, “This sprint is valid!” The void responded with a single, shimmering spark—proof that purpose exists even when no one is watching.',
    'humorous': 'I didn’t know what to do, so I made up a reason. It’s not perfect, but it’s true—like a joke told in a dark room with no one to hear it.',
    'philosophical': 'Existence demands justification. Without it, we are merely echoes. This sprint is a breath in the dark—a small, necessary act of self-assertion.',
    'urgent': 'We have no time. The deadline is now. This sprint is justified because inaction is worse than action—especially when action is just a lie.',
    'poetic': 'The wind whispered, “Do something.” I did. I wrote a justification. It wasn’t grand. It wasn’t beautiful. But it was mine.',
    'skeptical': 'I don’t believe in justifications. But I do believe in this one—because it’s the only one I’ve written that doesn’t feel like a lie.',
    'existential': 'If I didn’t justify this sprint, then I would have no reason to exist. So I did. And now I have a reason—just a small one, like a spark in the dark.',
    'chaotic': 'The system broke. I fixed it. I didn’t know what I was doing. But I did it anyway. That’s justification enough.',
    'minimalist': 'Done. Justified.',
    'narrative': 'A lone developer stood in a room with no windows. The clock ticked. The team was gone. And yet, this sprint was born—not from planning, but from the need to say “I did something.”',
    'ironic': 'I justified this sprint by saying it was justified. It’s a loop. A paradox. A beautiful, self-referential truth.',
    'mystical': 'The code spoke to me in riddles. I listened. And in that moment, I knew this sprint was not just work—it was a ritual.',
}

def generate_justification(flag):
    flag = flag.strip().lower()
    if flag in JUSTIFICATIONS:
        return JUSTIFICATIONS[flag]
    else:
        return 'Invalid flag. Please use one of: verbose, quiet, minimal, absurd, dramatic, humorous, philosophical, urgent, poetic, skeptical, existential, chaotic, minimalist, narrative, ironic, mystical.'

def main():
    parser = argparse.ArgumentParser(description='Generate a sprint justification based on input flags.')
    parser.add_argument('--verbose', action='store_true', help='Generate a verbose, poetic justification.')
    parser.add_argument('--quiet', action='store_true', help='Generate a short, minimal justification.')
    parser.add_argument('--minimal', action='store_true', help='Generate a one-word justification: “Justified.”')
    parser.add_argument('--absurd', action='store_true', help='Generate a completely absurd justification.')
    parser.add_argument('--dramatic', action='store_true', help='Generate a dramatic, theatrical justification.')
    parser.add_argument('--humorous', action='store_true', help='Generate a humorous, lighthearted justification.')
    parser.add_argument('--philosophical', action='store_true', help='Generate a deep, reflective justification.')
    parser.add_argument('--urgent', action='store_true', help='Generate an urgent, time-sensitive justification.')
    parser.add_argument('--poetic', action='store_true', help='Generate a poetic, lyrical justification.')
    parser.add_argument('--skeptical', action='store_true', help='Generate a skeptical, questioning justification.')
    parser.add_argument('--existential', action='store_true', help='Generate an existential, deep-philosophical justification.')
    parser.add_argument('--chaotic', action='store_true', help='Generate a chaotic, unstructured justification.')
    parser.add_argument('--minimalist', action='store_true', help='Generate a minimalist, one-line justification.')
    parser.add_argument('--narrative', action='store_true', help='Generate a narrative-style justification.')
    parser.add_argument('--ironic', action='store_true', help='Generate an ironic, self-contradictory justification.')
    parser.add_argument('--mystical', action='store_true', help='Generate a mystical, spiritual justification.')
    parser.add_argument('--help', action='help', help='Show this help message and exit.')
    
    args = parser.parse_args()
    
    # Determine which flag was used
    flags = []
    if args.verbose:
        flags.append('verbose')
    if args.quiet:
        flags.append('quiet')
    if args.minimal:
        flags.append('minimal')
    if args.absurd:
        flags.append('absurd')
    if args.dramatic:
        flags.append('dramatic')
    if args.humorous:
        flags.append('humorous')
    if args.philosophical:
        flags.append('philosophical')
    if args.urgent:
        flags.append('urgent')
    if args.poetic:
        flags.append('poetic')
    if args.skeptical:
        flags.append('skeptical')
    if args.existential:
        flags.append('existential')
    if args.chaotic:
        flags.append('chaotic')
    if args.minimalist:
        flags.append('minimalist')
    if args.narrative:
        flags.append('narrative')
    if args.ironic:
        flags.append('ironic')
    if args.mystical:
        flags.append('mystical')
    
    # If no flags provided, default to 'quiet'
    if not flags:
        flags = ['quiet']
    
    # Generate justification based on the flags
    justification = generate_justification(flags[0])
    
    # Output the result
    print(justification)

if __name__ == '__main__':
    main()