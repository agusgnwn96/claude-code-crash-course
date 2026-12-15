from pathlib import Path

import pygame

SOUND_FILE = Path(__file__).resolve().parent / "ulala-man.mp3"


def main():
    pygame.mixer.init()
    try:
        pygame.mixer.music.load(SOUND_FILE)
        pygame.mixer.music.play()
        # play() returns immediately, so wait for the track to finish.
        while pygame.mixer.music.get_busy():
            pygame.time.wait(100)
    finally:
        pygame.mixer.quit()


if __name__ == "__main__":
    main()
