
import os
import sys
from pathlib import Path
import shutil


# Diretório principal do projeto
PROJECT_DIR = Path(__file__).resolve().parent


# Localização dos recursos internos
def resource_path(*parts):
    if getattr(sys, "frozen", False):
        base = Path(sys._MEIPASS)
    else:
        base = PROJECT_DIR

    return base.joinpath(*parts)


# Diretório para dados do usuário
if getattr(sys, "frozen", False):
    USER_DATA_DIR = (
        Path(os.getenv("APPDATA", Path.home() / "AppData" / "Roaming"))
        / "Mena Assistant"
    )
else:
    USER_DATA_DIR = PROJECT_DIR / "config"

USER_DATA_DIR.mkdir(parents=True, exist_ok=True)


# Arquivo de preferências
PREFERENCES_PATH = USER_DATA_DIR / "preferences.json"


def inicializar_preferencias():
    if not PREFERENCES_PATH.exists():
        modelo = resource_path("config", "preferences.default.json")
        shutil.copy2(modelo, PREFERENCES_PATH)

    return PREFERENCES_PATH
