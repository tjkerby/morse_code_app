"""
Utility functions for the Morse code app
"""

def print_morse_chart():
    """
    Print a reference chart of Morse code characters
    """
    from morse_logic import MORSE_CODE_DICT
    
    print("\n=== Morse Code Reference Chart ===")
    print("Letters:")
    letters = [(k, v) for k, v in MORSE_CODE_DICT.items() if k.isalpha()]
    for i in range(0, len(letters), 6):
        row = letters[i:i+6]
        for letter, code in row:
            print(f"{letter}: {code:<6}", end="  ")
        print()
    
    print("\nNumbers:")
    numbers = [(k, v) for k, v in MORSE_CODE_DICT.items() if k.isdigit()]
    for i in range(0, len(numbers), 5):
        row = numbers[i:i+5]
        for num, code in row:
            print(f"{num}: {code:<6}", end="  ")
        print()
    
    print("\nPunctuation:")
    punct = [(k, v) for k, v in MORSE_CODE_DICT.items() 
             if not k.isalpha() and not k.isdigit() and k != ' ']
    for i in range(0, len(punct), 4):
        row = punct[i:i+4]
        for p, code in row:
            if p == '/':
                print(f"Space: {code:<6}", end="  ")
            else:
                print(f"{p}: {code:<6}", end="  ")
        print()
    print()

def get_user_choice(options):
    """
    Get user choice from a list of options
    
    Args:
        options (list): List of option strings
        
    Returns:
        int: Index of selected option (0-based)
    """
    while True:
        try:
            choice = int(input(f"\nSelect an option (1-{len(options)}): "))
            if 1 <= choice <= len(options):
                return choice - 1
        except ValueError:
            pass
        print(f"Please enter a number between 1 and {len(options)}")

def get_wpm_setting():
    """
    Get WPM setting from user
    
    Returns:
        int: WPM setting
    """
    while True:
        try:
            wpm = int(input("Enter speed in WPM (5-30): "))
            if 5 <= wpm <= 30:
                return wpm
            else:
                print("Please enter a value between 5 and 30.")
        except ValueError:
            print("Please enter a valid number.")

def show_progress(correct, total):
    """
    Show progress statistics
    
    Args:
        correct (int): Number of correct answers
        total (int): Total number of questions
    """
    if total > 0:
        accuracy = (correct / total) * 100
        print(f"\nProgress: {correct}/{total} correct ({accuracy:.1f}% accuracy)")
    else:
        print("\nNo attempts yet.")