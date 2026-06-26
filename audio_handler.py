"""
Audio generation and playback for Morse code
"""

import pygame
import time
import numpy as np

# Initialize pygame mixer
pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.mixer.init()

def generate_tone(frequency=800, duration=0.1, sample_rate=22050, amplitude=0.5):
    """
    Generate a tone using numpy and pygame
    
    Args:
        frequency (int): Frequency of the tone in Hz
        duration (float): Duration of the tone in seconds
        sample_rate (int): Sample rate for audio generation
        amplitude (float): Amplitude of the tone (0.0 to 1.0)
        
    Returns:
        pygame.mixer.Sound: Generated sound object
    """
    # Generate samples
    frames = int(duration * sample_rate)
    arr = np.zeros((frames, 2))  # Stereo
    
    # Generate sine wave
    for i in range(frames):
        wave_value = amplitude * np.sin(2 * np.pi * frequency * i / sample_rate)
        arr[i][0] = wave_value  # Left channel
        arr[i][1] = wave_value  # Right channel
    
    # Convert to pygame sound
    sound = pygame.sndarray.make_sound((arr * 32767).astype(np.int16))
    return sound

def play_morse_code(morse_code, wpm=20):
    """
    Play Morse code as audio
    
    Args:
        morse_code (str): Morse code string to play
        wpm (int): Words per minute speed
    """
    # Calculate timing based on WPM
    # Standard calculation: PARIS = 50 units, so WPM = (unit_time_in_seconds * 50) / 60
    unit_time = 60 / (50 * wpm)  # Time for one unit in seconds
    
    dit_duration = unit_time
    dah_duration = unit_time * 3
    intra_char_space = unit_time
    inter_char_space = unit_time * 3
    word_space = unit_time * 7
    
    # Generate sounds
    dit_sound = generate_tone(frequency=800, duration=dit_duration)
    dah_sound = generate_tone(frequency=800, duration=dah_duration)
    
    # Play each character
    for i, char in enumerate(morse_code):
        if char == '.':
            dit_sound.play()
            time.sleep(dit_duration + intra_char_space)
        elif char == '-':
            dah_sound.play()
            time.sleep(dah_duration + intra_char_space)
        elif char == ' ':
            # Space between characters
            time.sleep(inter_char_space - intra_char_space)
        elif char == '/':
            # Space between words
            time.sleep(word_space - intra_char_space)
    
    # Wait a bit after playing
    time.sleep(0.5)

def play_character_morse(character, wpm=20):
    """
    Play the Morse code for a single character
    
    Args:
        character (str): Character to play
        wpm (int): Words per minute speed
    """
    from morse_logic import text_to_morse
    morse = text_to_morse(character)
    play_morse_code(morse, wpm)