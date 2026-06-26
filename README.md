# Morse Code Learning Game

An interactive Python application for learning Morse code through progressive training methods.

## Features

- **Reference Chart**: Visual guide to all Morse code characters
- **Learning Mode**: Gradual character introduction using the Koch method
- **Quiz Mode**: Random character recognition testing
- **Translation Challenge**: Convert Morse code words to text
- **Sending Practice**: Type Morse code for English words (transmit mode)
- **Audio Playback**: Hear authentic Morse code sounds
- **Adjustable Speed**: Practice at different WPM (words per minute) settings

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the application with:
```
python main.py
```

### Game Modes

1. **Reference Chart**: View all Morse code characters for study
2. **Learning Mode**: Start with just 2 characters (E and T) and gradually add more as you achieve 90%+ accuracy
3. **Quiz Mode**: Test your knowledge with random characters
4. **Translation Challenge**: Translate entire words from Morse code
5. **Sending Practice**: Practice typing Morse code for English words

### Controls

- Follow the on-screen prompts to make selections
- Enter your guesses when prompted
- Type 'replay' to hear sounds again (in Learning and Quiz modes)
- Type 'skip' to advance to next level (in Translation Challenge)
- Type 'exit' to return to main menu at any time
- Adjust speed settings to match your skill level
- Press Ctrl+C to exit at any time

## Learning Methodology

This application uses the Koch method for teaching Morse code:
1. Start with just 2 characters (E and T)
2. Add one new character when you achieve 90%+ accuracy
3. Practice with all learned characters together
4. Gradually increase speed as skills improve

## Requirements

- Python 3.13 or higher
- pygame 2.5.0 or higher
- numpy 1.24.0 or higher

## License

This project is licensed under the MIT License.