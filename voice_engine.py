import os
import time
from gtts import gTTS
import pygame

class VoiceEngine:
    def __init__(self):
        pygame.mixer.init()
        self.cache_dir = "voice_cache"
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)

    def speak(self, text):
        if not text:
            return
            
        clean_text = "".join([c for c in text if c.isalpha() or c.isspace()]).strip()
        filename = os.path.join(self.cache_dir, f"{hash(clean_text)}.mp3")
        
        if not os.path.exists(filename):
            try:
                tts = gTTS(text=text, lang="tr", slow=False)
                tts.save(filename)
            except Exception as e:
                print(f"Ses sentezleme hatası: {e}")
                return

        try:
            pygame.mixer.music.load(filename)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(0.1)
        except Exception as e:
            print(f"Ses çalma hatası: {e}")