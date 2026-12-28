from pycaw.pycaw import AudioUtilities
from datetime import datetime
from urllib.parse import quote_plus
import subprocess as sp
import pyautogui as gui
import webbrowser, pyperclip

from voice.voice import falar

dispositivos = AudioUtilities.GetSpeakers()
interface = dispositivos.EndpointVolume

def abrir_aplicativo(frase):

    if "navegador" in frase:
        falar("Abrindo navegador")
        sp.Popen(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

    elif "explorador" in frase or "arquivo" in frase:
        falar("Abrindo o explorador de arquivos")
        sp.Popen("explorer.exe")

    else:
        falar("Desculpe, não entendi qual aplicativo você quer que eu abra. Pode repetir?")

def pesquisar(termo):
    falar("Esotu abrindo uma nova guia no seu navegador com a pesquisa.")

    pesquisa = quote_plus(termo)
    webbrowser.open(f"https://www.google.com/search?q={pesquisa}")

def digitar(texto):

    if texto == "ponto":   texto = "."
    if texto == "virgula": texto = ","
    if texto == "ponto de exclamacao":   texto = "!"
    if texto == "ponto de interrogacao": texto = "?"

    pyperclip.copy(texto)
    gui.hotkey("ctrl", "v")

def trocar_janela(): gui.hotkey("alt", "tab")
def min_janela():    gui.hotkey("win", "down")
def max_janela():    gui.hotkey("win", "up")
def fechar_janela(): gui.hotkey("alt", "f4")

def aumentar_volume():
    atual = interface.GetMasterVolumeLevelScalar()
    interface.SetMasterVolumeLevelScalar(min(1.0, atual + 0.1), None)

    falar(f"Volume atual: {atual}%")

def diminuir_volume():
    atual = interface.GetMasterVolumeLevelScalar()
    interface.SetMasterVolumeLevelScalar(max(0.0, atual - 0.1), None)

    falar(f"Volume atual: {atual}%")

def silenciar():
    interface.SetMute(not interface.GetMute(), None)

def informar_hora():
    horario = datetime.now().strftime("%H:%M")
    falar(f"Agora são {horario}")

