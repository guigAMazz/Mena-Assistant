
import json
import mediapipe as mp
import vosk

from piper_tts import PiperVoice, SynthesisConfig
from paths import resource_path, PREFERENCES_PATH, inicializar_preferencias


#* CONFIGURAÇÕES GERAIS

def carregar_valores():
    caminho = resource_path("config", "values.json")

    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

VALUES = carregar_valores()

PREFERENCES_DEFAULT = {
    "primeira_vez": True,
    "voz": "paul.onnx",
    "auto_start_voz": False,
    "auto_start_gestos": False,
    "closeby_voz": True
}

def carregar_preferencias():
    inicializar_preferencias()

    with open(PREFERENCES_PATH, "r", encoding="utf-8") as arquivo:
        preferencias = json.load(arquivo)

    for chave, valor in PREFERENCES_DEFAULT.items():
        preferencias.setdefault(chave, valor)

    with open(PREFERENCES_PATH, "w", encoding="utf-8") as arquivo:
        json.dump(preferencias, arquivo, indent=4, ensure_ascii=False)

    return preferencias

PREFERENCES = carregar_preferencias()

MODOS = {
    "digitacao": False,
    "apresentacao": False,
}




#* CONFIGURAÇÕES DO MEDIAPIPE
HandLandmarker = mp.tasks.vision.HandLandmarker

def mediapipe_init():
    BaseOptions = mp.tasks.BaseOptions
    HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
    VisionRunningMode = mp.tasks.vision.RunningMode

    return HandLandmarkerOptions(
        base_options=BaseOptions(
            model_asset_path=str(
                resource_path("models", "hand_landmarker.task")
            )
        ),
        running_mode=VisionRunningMode.VIDEO,
        num_hands=1
    )


#* CONFIGURAÇÕES DO VOSK
modelo = vosk.Model(str(resource_path("models", "vosk-model-small-pt-0.3")))
Recognizer = vosk.KaldiRecognizer(modelo, 16000)


#* CONFIGURAÇÕES DO PIPER-TTS
Voice = PiperVoice.load(str(resource_path("models", "voices", PREFERENCES["voz"])))
VoiceConfig = SynthesisConfig(volume=VALUES["voz"]["volume"], length_scale=VALUES["voz"]["ritmo"])
