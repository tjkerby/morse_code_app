"""
Main entry point for the Morse Code Learning Game
"""

import sys
from morse_logic import text_to_morse
from game_modes import LearningGame, QuizGame, TranslateGame
from utils import print_morse_chart, get_user_choice, get_wpm_setting, show_progress
from audio_handler import play_character_morse

def main_menu():
    """
    Display main menu and get user selection
    
    Returns:
        int: Menu selection
    """
    print("\n=== Morse Code Learning Game ===")
    print("1. Reference Chart")
    print("2. Learning Mode (Koch Method)")
    print("3. Learning Mode (Start at Specific Level)")
    print("4. Quiz Mode")
    print("5. Translation Challenge")
    print("6. Translation Challenge (Start at Specific Level)")
    print("7. Sending Practice (Transmit Mode)")
    print("8. Exit")
    
    return get_user_choice([
        "Reference Chart",
        "Learning Mode (Koch Method)",
        "Learning Mode (Start at Specific Level)",
        "Quiz Mode",
        "Translation Challenge",
        "Translation Challenge (Start at Specific Level)",
        "Sending Practice (Transmit Mode)",
        "Exit"
    ])

def reference_chart_mode():
    """Display the Morse code reference chart"""
    print_morse_chart()
    input("\nPress Enter to continue...")

def learning_mode():
    """Run the learning mode based on Koch method"""
    print("\n=== Learning Mode ===")
    print("This mode introduces characters gradually.")
    print("Start with just 2 characters and add more as you improve.")
    print("Type 'exit' at any time to return to the main menu.")
    
    wpm = get_wpm_setting()
    game = LearningGame()
    game.wpm = wpm
    
    print(f"\nStarting with {game.characters_learned} characters at {wpm} WPM")
    print("Characters available:", " ".join(game.get_available_characters()))
    
    # Small delay to ensure proper timing
    import time
    time.sleep(0.1)
    
    # Introduce the starting characters
    print("\nIntroducing starting characters:")
    from morse_logic import get_character_list
    char_list = get_character_list()
    for i in range(min(2, len(char_list))):
        char = char_list[i]
        print(f"Character {i+1}: '{char}'")
        play_character_morse(char, game.wpm)
        input("Press Enter to continue...")
    
    while True:
        char, guess, correct = game.play_and_ask()
        
        # Check if user wants to exit
        if guess == 'exit':
            print("\nExiting Learning Mode...")
            break
            
        # Check if ready to advance
        if game.check_progress():
            print(f"\nCongratulations! You've achieved {game.target_accuracy*100:.0f}% accuracy.")
            if game.advance_level():
                char_list = game.get_available_characters()
                print(f"Characters available: {' '.join(char_list)}")
                # Reset counters for new level
                print("Progress reset for new character.")
            else:
                print("You've mastered all characters!")
        
        show_progress(game.correct_count, game.total_count)

def quiz_mode():
    """Run the quiz mode"""
    print("\n=== Quiz Mode ===")
    print("Test your knowledge with random characters.")
    print("Type 'exit' at any time to return to the main menu.")
    
    wpm = get_wpm_setting()
    game = QuizGame(wpm)
    
    while True:
        char, guess, correct = game.play_and_ask()
        
        # Check if user wants to exit
        if guess == 'exit':
            print("\nExiting Quiz Mode...")
            break
            
        stats = game.get_stats()
        show_progress(stats["correct"], stats["total"])

def translate_mode():
    """Run the translation challenge mode"""
    print("\n=== Translation Challenge ===")
    print("Translate Morse code messages into text.")
    print("Progressive difficulty levels with real messages.")
    print("Type 'skip' to advance to next level, 'replay' to hear again, or 'exit' to return to main menu.")
    
    wpm = get_wpm_setting()
    game = TranslateGame(wpm)
    
    print(f"\nStarting at Level 1 with message: SOS")
    
    while True:
        message, guess, correct = game.play_and_ask()
        
        # Check if user wants to exit
        if guess == 'exit':
            print("\nExiting Translation Challenge...")
            break
            
        stats = game.get_stats()
        show_progress(stats["correct"], stats["total"])
        print(f"Current level: {game.current_level + 1}")

def translate_mode_custom_start():
    """Run the translation challenge mode starting at a specific level"""
    print("\n=== Translation Challenge (Custom Start) ===")
    print("Start at a specific level in the translation progression.")
    print("Type 'skip' to advance to next level, 'replay' to hear again, or 'exit' to return to main menu.")
    
    # Show available levels
    from game_modes import TranslateGame
    temp_game = TranslateGame()
    print(f"\nAvailable levels (0-{len(temp_game.messages)-1}):")
    for i, message in enumerate(temp_game.messages[:10]):  # Show first 10 levels
        print(f"  Level {i}: {message}")
    
    if len(temp_game.messages) > 10:
        print(f"  ... and {len(temp_game.messages) - 10} more levels")
    
    # Get starting level from user
    while True:
        try:
            level = int(input(f"\nSelect starting level (0-{len(temp_game.messages)-1}): "))
            if 0 <= level < len(temp_game.messages):
                break
            else:
                print(f"Please enter a number between 0 and {len(temp_game.messages)-1}")
        except ValueError:
            print("Please enter a valid number.")
    
    wpm = get_wpm_setting()
    game = TranslateGame(wpm, level)
    
    print(f"\nStarting at Level {level + 1} with message: {temp_game.messages[level]}")
    
    while True:
        message, guess, correct = game.play_and_ask()
        
        # Check if user wants to exit
        if guess == 'exit':
            print("\nExiting Translation Challenge...")
            break
            
        stats = game.get_stats()
        show_progress(stats["correct"], stats["total"])
        print(f"Current level: {game.current_level + 1}")

def learning_mode_custom_start():
    """Run the learning mode starting at a specific level"""
    print("\n=== Learning Mode (Custom Start) ===")
    print("Start at a specific level in the learning progression.")
    print("Type 'exit' at any time to return to the main menu.")
    
    from morse_logic import get_character_list
    char_list = get_character_list()
    
    print(f"\nAvailable characters (0-{len(char_list)-1}):")
    for i, char in enumerate(char_list[:20]):  # Show first 20 characters
        print(f"  {i}: {char}", end="  ")
        if (i + 1) % 10 == 0:
            print()
    
    if len(char_list) > 20:
        print(f"\n  ... and {len(char_list) - 20} more characters")
    
    # Get starting level from user
    while True:
        try:
            level = int(input(f"\nSelect starting level (0-{len(char_list)-1}): "))
            if 0 <= level < len(char_list):
                break
            else:
                print(f"Please enter a number between 0 and {len(char_list)-1}")
        except ValueError:
            print("Please enter a valid number.")
    
    wpm = get_wpm_setting()
    game = LearningGame(level + 1)  # characters_learned is 1-indexed
    game.wpm = wpm
    
    print(f"\nStarting at level {level} with character '{char_list[level]}' at {wpm} WPM")
    print("Characters available:", " ".join(game.get_available_characters()))
    
    # Introduce the starting character
    game.introduce_new_character()
    
    while True:
        char, guess, correct = game.play_and_ask()
        
        # Check if user wants to exit
        if guess == 'exit':
            print("\nExiting Learning Mode...")
            break
            
        # Check if ready to advance
        if game.check_progress():
            print(f"\nCongratulations! You've achieved {game.target_accuracy*100:.0f}% accuracy.")
            if game.advance_level():
                char_list = game.get_available_characters()
                print(f"Characters available: {' '.join(char_list)}")
                # Reset counters for new level
                print("Progress reset for new character.")
            else:
                print("You've mastered all characters!")
        
        show_progress(game.correct_count, game.total_count)

def sending_practice_mode():
    """Practice sending Morse code by typing it out"""
    print("\n=== Sending Practice (Transmit Mode) ===")
    print("Practice sending Morse code by typing dots (.) and dashes (-)")
    print("Enter 'exit' at any time to return to the main menu")
    
    from morse_logic import MORSE_CODE_DICT, text_to_morse
    import random
    
    # Create reverse lookup for checking answers
    morse_to_char = {v: k for k, v in MORSE_CODE_DICT.items()}
    
    # Simple words for practice
    practice_words = [
        "SOS", "HELLO", "WORLD", "MORSE", "CODE", "HELP", "THANK", "GOOD", "MORNING",
        "QUIZ", "TEST", "PRACTICE", "LEARN", "STUDY", "FOCUS", "TRAIN", "SKILL"
    ]
    
    correct_count = 0
    total_count = 0
    
    while True:
        # Select a random word to practice
        word = random.choice(practice_words)
        morse_solution = text_to_morse(word)
        
        print(f"\nWord to send: {word}")
        print("Type the Morse code using dots (.) and dashes (-)")
        print("Separate letters with spaces, words with slash (/)")
        print("Example: SOS = ... --- ...")
        
        user_input = input("Your Morse code: ").strip()
        
        # Check if user wants to exit
        if user_input.lower() == 'exit':
            print("\nExiting Sending Practice...")
            break
            
        total_count += 1
        
        # Check if correct
        if user_input == morse_solution:
            correct_count += 1
            print("✅ Correct!")
        else:
            print(f"❌ Incorrect. The correct Morse code is: {morse_solution}")
            
        # Show progress
        if total_count > 0:
            accuracy = (correct_count / total_count) * 100
            print(f"Progress: {correct_count}/{total_count} correct ({accuracy:.1f}% accuracy)")
        
        # Ask if they want to continue
        continue_practice = input("\nContinue? (y/n): ").lower()
        if continue_practice != 'y' and continue_practice != 'yes':
            print("\nExiting Sending Practice...")
            break

def main():
    """Main game loop"""
    print("Welcome to the Morse Code Learning Game!")
    print("Learn to understand Morse code through progressive training.")
    
    while True:
        choice = main_menu()
        
        if choice == 0:
            reference_chart_mode()
        elif choice == 1:
            learning_mode()
        elif choice == 2:
            learning_mode_custom_start()
        elif choice == 3:
            quiz_mode()
        elif choice == 4:
            translate_mode()
        elif choice == 5:
            translate_mode_custom_start()
        elif choice == 6:
            sending_practice_mode()
        elif choice == 7:
            print("\nThanks for playing the Morse Code Learning Game!")
            print("Keep practicing to improve your Morse code skills!")
            print("73 and goodbye!")
            sys.exit(0)

if __name__ == "__main__":
    main()