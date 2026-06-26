"""
Different game mode implementations for Morse code learning
"""

import random
import time
from morse_logic import text_to_morse, get_character_list, get_character_by_index
from audio_handler import play_character_morse

class LearningGame:
    """
    Learning mode based on the Koch method
    """
    def __init__(self, start_chars=2):
        self.characters_learned = start_chars
        self.correct_count = 0
        self.total_count = 0
        self.target_accuracy = 0.9  # 90% accuracy needed to advance
        self.wpm = 15  # Starting words per minute
        
    def get_available_characters(self):
        """
        Get list of characters available for testing based on current progress
        
        Returns:
            list: Available characters
        """
        char_list = get_character_list()
        return char_list[:self.characters_learned]
    
    def generate_character(self):
        """
        Generate a random character from available characters with weighting.
        Newer characters (last 25% of learned characters) have higher probability.
        
        Returns:
            str: Random character
        """
        available_chars = self.get_available_characters()
        
        if len(available_chars) <= 1:
            return available_chars[0] if available_chars else None
            
        # Calculate how many characters to consider as "new"
        # We'll consider the last 25% as new characters, but at least 1
        new_char_count = max(1, len(available_chars) // 4)
        if new_char_count < 1:
            new_char_count = 1
            
        # Get the indices for new and old characters
        new_chars_start_index = max(0, len(available_chars) - new_char_count)
        new_chars = available_chars[new_chars_start_index:]
        old_chars = available_chars[:new_chars_start_index]
        
        # 50% chance of selecting from new characters, 50% from old characters
        if new_chars and (not old_chars or random.random() < 0.5):
            return random.choice(new_chars)
        elif old_chars:
            return random.choice(old_chars)
        else:
            return random.choice(available_chars)
    
    def play_and_ask(self):
        """
        Play a character's Morse code and ask user to identify it
        
        Returns:
            tuple: (character_played, user_guess, correct)
        """
        char = self.generate_character()
        print(f"\nListening... (Press Enter to reveal answer)")
        play_character_morse(char, self.wpm)
        
        # Ask for user input with replay option
        while True:
            user_input = input("What character was that? (type 'replay' to hear again, 'exit' to quit) ").strip().upper()
            
            # Check if user wants to replay
            if user_input == 'REPLAY':
                print("Replaying...")
                play_character_morse(char, self.wpm)
                continue
                
            # Check if user wants to exit
            if user_input == 'EXIT':
                return None, 'exit', False
                
            break
            
        correct = user_input == char
        self.total_count += 1
        
        # Provide visual feedback with emojis and delay
        import time
        if correct:
            self.correct_count += 1
            print(f"✅ Correct! That was '{char}'")
        else:
            print(f"❌ Incorrect. That was '{char}', you entered '{user_input}'")
            
        # Brief delay to let user internalize the result
        time.sleep(0.5)
            
        return char, user_input, correct
    
    def get_character_weights_info(self):
        """
        Get information about character weighting for debugging.
        
        Returns:
            dict: Information about character weighting
        """
        available_chars = self.get_available_characters()
        
        if len(available_chars) <= 1:
            return {"total_chars": len(available_chars), "new_chars": [], "old_chars": available_chars}
            
        # Calculate how many characters to consider as "new"
        new_char_count = max(1, len(available_chars) // 4)
        if new_char_count < 1:
            new_char_count = 1
            
        # Get the indices for new and old characters
        new_chars_start_index = max(0, len(available_chars) - new_char_count)
        new_chars = available_chars[new_chars_start_index:]
        old_chars = available_chars[:new_chars_start_index]
        
        return {
            "total_chars": len(available_chars),
            "new_chars": new_chars,
            "old_chars": old_chars,
            "new_char_count": len(new_chars),
            "old_char_count": len(old_chars)
        }
    
    def check_progress(self):
        """
        Check if user has achieved target accuracy to advance to next character
        
        Returns:
            bool: True if ready to advance, False otherwise
        """
        if self.total_count >= 10:  # Need at least 10 attempts
            accuracy = self.correct_count / self.total_count
            if accuracy >= self.target_accuracy:
                return True
        return False

    def introduce_new_character(self):
        """
        Introduce and play the sound for the newest character
        """
        char_list = get_character_list()
        if self.characters_learned <= len(char_list):
            new_char = char_list[self.characters_learned - 1]
            print(f"\n🎉 New character introduced: '{new_char}'")
            print(f"Listening to '{new_char}'... (Press Enter to continue)")
            play_character_morse(new_char, self.wpm)
            
            # Give option to replay the new character
            while True:
                replay_input = input("Press Enter to continue, or type 'replay' to hear again: ").strip().lower()
                if replay_input == 'replay':
                    print("Replaying...")
                    play_character_morse(new_char, self.wpm)
                else:
                    break
    
    def advance_level(self):
        """
        Advance to next level by adding a new character
        
        Returns:
            bool: True if advanced, False if at maximum
        """
        char_list = get_character_list()
        if self.characters_learned < len(char_list):
            self.characters_learned += 1
            # Reset counters for new level
            self.correct_count = 0
            self.total_count = 0
            
            # Introduce the new character with audio
            self.introduce_new_character()
            return True
        return False

class QuizGame:
    """
    Random character quiz mode
    """
    def __init__(self, wpm=15):
        self.wpm = wpm
        self.correct_count = 0
        self.total_count = 0
    
    def play_and_ask(self):
        """
        Play a random character's Morse code and ask user to identify it
        
        Returns:
            tuple: (character_played, user_guess, correct)
        """
        # Use all characters for quiz mode
        char = random.choice(get_character_list())
        print(f"\nListening... (Press Enter to reveal answer)")
        play_character_morse(char, self.wpm)
        
        # Ask for user input with replay option
        while True:
            user_input = input("What character was that? (type 'replay' to hear again, 'exit' to quit) ").strip().upper()
            
            # Check if user wants to replay
            if user_input == 'REPLAY':
                print("Replaying...")
                play_character_morse(char, self.wpm)
                continue
                
            # Check if user wants to exit
            if user_input == 'EXIT':
                return None, 'exit', False
                
            break
            
        correct = user_input == char
        self.total_count += 1
        
        # Provide visual feedback with emojis and delay
        import time
        if correct:
            self.correct_count += 1
            print(f"✅ Correct! That was '{char}'")
        else:
            print(f"❌ Incorrect. That was '{char}', you entered '{user_input}'")
            
        # Brief delay to let user internalize the result
        time.sleep(0.5)
            
        return char, user_input, correct
    
    def get_stats(self):
        """
        Get current statistics
        
        Returns:
            dict: Statistics dictionary
        """
        accuracy = (self.correct_count / self.total_count * 100) if self.total_count > 0 else 0
        return {
            "correct": self.correct_count,
            "total": self.total_count,
            "accuracy": accuracy
        }

class TranslateGame:
    """
    Text translation game mode with progressive difficulty levels
    """
    def __init__(self, wpm=15, start_level=0):
        self.wpm = wpm
        self.correct_count = 0
        self.total_count = 0
        self.current_level = start_level
        # Progressive difficulty levels with real messages
        self.messages = [
            "SOS",           # Level 0 - Emergency signal
            "HELLO",         # Level 1 - Basic greeting
            "WORLD",         # Level 2 - Simple word
            "MORSE CODE",    # Level 3 - Two words
            "HELP",          # Level 4 - Short command
            "THANK YOU",     # Level 5 - Common phrase
            "GOOD MORNING",  # Level 6 - Longer phrase
            "HOW ARE YOU",   # Level 7 - Question
            "NICE TO MEET YOU", # Level 8 - Complex phrase
            "MORSE CODE IS FUN", # Level 9 - Full sentence
            "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG", # Level 10 - Pangram
        ]
    
    def get_message_for_level(self, level):
        """
        Get the message for a specific level
        
        Args:
            level (int): Level index
            
        Returns:
            str: Message for the level
        """
        if 0 <= level < len(self.messages):
            return self.messages[level]
        # Fallback to random word if level is out of range
        common_chars = ['E', 'T', 'A', 'O', 'I', 'N', 'S', 'H', 'R', 'D', 'L', 'U']
        length = min(5 + level, 10)  # Increase length with level
        return ''.join(random.choice(common_chars) for _ in range(length))
    
    def get_next_message(self):
        """
        Get the next message based on current level
        
        Returns:
            str: Next message to translate
        """
        return self.get_message_for_level(self.current_level)
    
    def play_and_ask(self):
        """
        Play a message's Morse code and ask user to translate it
        
        Returns:
            tuple: (message_played, user_guess, correct)
        """
        message = self.get_next_message()
        print(f"\nLevel {self.current_level + 1}: Listening to message... (Press Enter to reveal answer)")
        morse = text_to_morse(message)
        
        # Play each character with appropriate spacing
        from audio_handler import play_morse_code
        play_morse_code(morse, self.wpm)
        
        # Ask for user input with replay option
        while True:
            user_input = input("What message was that? (type 'replay' to hear again, 'skip' to advance level, 'exit' to quit) ").strip().upper()
            
            # Check if user wants to replay
            if user_input == 'REPLAY':
                print("Replaying...")
                play_morse_code(morse, self.wpm)
                continue
                
            # Check if user wants to skip level
            if user_input == 'SKIP':
                print(f"Skipping level {self.current_level + 1}. Moving to next level.")
                self.current_level = min(self.current_level + 1, len(self.messages) - 1)
                return message, 'skip', False
                
            # Check if user wants to exit
            if user_input == 'EXIT':
                return None, 'exit', False
                
            break
            
        correct = user_input == message.upper()
        self.total_count += 1
        
        # Provide visual feedback with emojis and delay
        import time
        if correct:
            self.correct_count += 1
            print(f"✅ Correct! That was '{message}'")
            # Advance to next level on success
            self.current_level = min(self.current_level + 1, len(self.messages) - 1)
        else:
            print(f"❌ Incorrect. That was '{message}', you entered '{user_input}'")
            
        # Brief delay to let user internalize the result
        time.sleep(0.5)
            
        return message, user_input, correct
    
    def get_stats(self):
        """
        Get current statistics
        
        Returns:
            dict: Statistics dictionary
        """
        accuracy = (self.correct_count / self.total_count * 100) if self.total_count > 0 else 0
        return {
            "correct": self.correct_count,
            "total": self.total_count,
            "accuracy": accuracy
        }