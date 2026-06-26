"""
Morse code conversion and timing functions
"""

# International Morse Code dictionary
MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-', 
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.', '!': '-.-.--',
    '/': '-..-.', '(': '-.--.', ')': '-.--.-', '&': '.-...', ':': '---...',
    ';': '-.-.-.', '=': '-...-', '+': '.-.-.', '-': '-....-', '_': '..--.-',
    '"': '.-..-.', '$': '...-..-', '@': '.--.-.', ' ': '/'
}

# Reverse dictionary for decoding
REVERSE_MORSE_DICT = {v: k for k, v in MORSE_CODE_DICT.items()}

def text_to_morse(text):
    """
    Convert text to Morse code
    
    Args:
        text (str): Text to convert
        
    Returns:
        str: Morse code representation
    """
    morse_code = []
    for char in text.upper():
        if char in MORSE_CODE_DICT:
            morse_code.append(MORSE_CODE_DICT[char])
        else:
            # Skip unrecognized characters
            continue
    return ' '.join(morse_code)

def morse_to_text(morse):
    """
    Convert Morse code to text
    
    Args:
        morse (str): Morse code to convert (with spaces between letters)
        
    Returns:
        str: Text representation
    """
    text = []
    words = morse.split(' / ')
    for word in words:
        letters = word.split(' ')
        word_text = ''
        for letter in letters:
            if letter in REVERSE_MORSE_DICT:
                word_text += REVERSE_MORSE_DICT[letter]
        text.append(word_text)
    return ' '.join(text)

def get_character_list():
    """
    Get list of characters ordered by frequency (based on English letter frequency)
    for the Koch method learning approach.
    
    Returns:
        list: Characters ordered by frequency
    """
    # Based on English letter frequency, with space added
    return ['E', 'T', 'A', 'O', 'I', 'N', 'S', 'H', 'R', 'D', 'L', 'U', 'C', 'M', 'W',
            'F', 'G', 'Y', 'P', 'B', 'V', 'K', 'J', 'X', 'Q', 'Z', '0', '1', '2', '3',
            '4', '5', '6', '7', '8', '9', '.', ',', '?', "'", '-', '/', '(', ')', '&',
            ':', ';', '=', '+', '_', '"', '$', '@', '!']

def get_character_by_index(index):
    """
    Get character by index from the frequency ordered list
    
    Args:
        index (int): Index of character to retrieve
        
    Returns:
        str: Character at specified index, or None if out of range
    """
    chars = get_character_list()
    if 0 <= index < len(chars):
        return chars[index]
    return None