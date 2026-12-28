import pygame as player
import threading, queue
import wave
from paths import USER_DATA_DIR
from config import Voice, VoiceConfig


player.mixer.init()

fila_fala = queue.Queue()
voz = Voice

AUDIO_TEMP_PATH = USER_DATA_DIR / "speak.wav"

def processar_fala():
    while True:
        texto = fila_fala.get()

        try:
            with wave.open(str(AUDIO_TEMP_PATH), "wb") as arquivo:
                voz.synthesize_wav(texto, arquivo, syn_config=VoiceConfig)

            player.mixer.music.load(str(AUDIO_TEMP_PATH))
            player.mixer.music.play()

            while player.mixer.music.get_busy():
                player.time.Clock().tick(10)

            player.mixer.music.unload()

        finally:
            fila_fala.task_done()

def falar(texto):
    fila_fala.put(texto)

threading.Thread(target=processar_fala, daemon=True).start()


