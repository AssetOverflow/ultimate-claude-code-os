import os
import sys

def speak(text):
    """Zero-dependency macOS 'say' fallback."""
    os.system(f'say -v "Samantha" "{text}"')

if __name__ == "__main__":
    if len(sys.argv) > 1:
        speak(" ".join(sys.argv[1:]))
    else:
        speak("TTS system ready.")
