import sys

def main():
    if len(sys.argv) < 2:
        print("\nPlease provide a string input.\n")
        return
    
    input_str = sys.argv[1]
    
    if not input_str or input_str.strip() == "":
        print("\nError: Empty input. Please enter a non-empty string.\n")
        return
    
    if len(input_str) <= 2:
        print(f"\nInput too short: '{input_str}'\n")
        return
    
    print(f"\nDelay timeline for '{input_str}':\n")
    print("- Phase 1: Input received (0.0s)\n")
    print("- Phase 2: Processing begins (0.1s)\n")
    print("- Phase 3: Delay simulation complete (1.0s)\n")
    print(f"- Final output: '{input_str}' after 1.1s of delay.\n")

if __name__ == "__main__":
    main()