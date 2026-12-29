import cv2
import mediapipe as mp
import sounddevice as sd
import threading, queue, json, time, sys

import config
import gestures.control as ctrl
import voice.interpreter as vc
from interface.interface import InterfaceApplication
from interface.inicio import InitialInterface

from PySide6.QtCore import QThread, Signal
from PySide6.QtWidgets import QApplication
from datetime import datetime


#* ==========================
#* FILAS E CONTROLE
#* ==========================

fila_comandos = queue.Queue()
fila_audio = queue.Queue()

encerrar = threading.Event()

voz_ativo = threading.Event()
gestos_ativo = threading.Event()

if config.PREFERENCES["auto_start_voz"]: voz_ativo.set()
if config.PREFERENCES["auto_start_gestos"]: gestos_ativo.set()


#* ==========================
#* RECONHECIMENTO DE VOZ
#* ==========================

def receber_audio(indata, frames, tempo, status):

    if status:
        print(status)

    if voz_ativo.is_set():
        fila_audio.put(bytes(indata))

def processar_audio():

    while not encerrar.is_set():

        if not voz_ativo.is_set():
            time.sleep(0.05)
            continue

        try:
            dados = fila_audio.get(timeout=0.1)

        except queue.Empty:
            continue

        if config.Recognizer.AcceptWaveform(dados):

            resultado = json.loads(config.Recognizer.Result())
            texto = resultado["text"].strip().lower()

            if texto and voz_ativo.is_set():
                fila_comandos.put(texto)

def iniciar_microfone():

    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype="int16", channels=1, callback=receber_audio):
        while not encerrar.is_set():
            sd.sleep(100)


#* ==========================
#* THREAD PRINCIPAL
#* ==========================

class Thread(QThread):

    estado = Signal(str)
    comando = Signal(str)
    quadro_camera = Signal(object)

    def run(self):

        camera = None
        detector = None
        tempo_inicial = 0

        try:
            while not self.isInterruptionRequested():

                ## ----- COMANDOS DE VOZ -----

                while not fila_comandos.empty():

                    comando = fila_comandos.get()

                    if voz_ativo.is_set():
                        print("Comando recebido:", comando)
                        self.comando.emit(comando)

                        if not vc.interpretar(comando):
                            self.requestInterruption()
                            break

                if self.isInterruptionRequested():
                    break

                ## ----- CÂMERA -----

                if not gestos_ativo.is_set():
                    if camera is not None:
                        camera.release()
                        camera = None
                    if detector is not None:
                        detector.close()
                        detector = None
                    self.msleep(80)
                    continue

                if camera is None:
                    camera = cv2.VideoCapture(0)

                    if not camera.isOpened():
                        camera.release()
                        camera = None
                        gestos_ativo.clear()
                        self.estado.emit("Seu computador não possui Webcam. Não é possível usar os gestos.")
                        continue

                    try:
                        detector = config.HandLandmarker.create_from_options(config.mediapipe_init())
                        tempo_inicial = time.monotonic()
                        self.estado.emit("Gestos ativos")
                    except Exception as erro:
                        camera.release()
                        camera = None
                        detector = None
                        gestos_ativo.clear()
                        self.estado.emit(f"Erro: {erro}")
                        print("Erro na thread:", erro)
                        continue

                sucesso, imagem = camera.read()

                if not sucesso:
                    self.msleep(10)
                    continue

                imagem = cv2.flip(imagem, 1)
                imagem_rgb = cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB)
                imagem_mp = mp.Image(image_format=mp.ImageFormat.SRGB, data=imagem_rgb)

                timestamp = int((time.monotonic() - tempo_inicial) * 1000)

                resultado = detector.detect_for_video(imagem_mp, timestamp)

                if resultado.hand_landmarks:

                    for indice, mao in enumerate(resultado.hand_landmarks):

                        lado = resultado.handedness[indice][0].category_name

                        altura, largura, _ = imagem.shape

                        ctrl.main(mao, lado)

                        if lado == "Left":

                            x1 = (config.VALUES["cursor"]["area_movimento"]["x_min"]
                                + config.VALUES["cursor"]["area_movimento"]["x_desloc"])

                            x2 = (config.VALUES["cursor"]["area_movimento"]["x_max"]
                                + config.VALUES["cursor"]["area_movimento"]["x_desloc"])

                        else:

                            x1 = (config.VALUES["cursor"]["area_movimento"]["x_min"]
                                - config.VALUES["cursor"]["area_movimento"]["x_desloc"])

                            x2 = (config.VALUES["cursor"]["area_movimento"]["x_max"]
                                - config.VALUES["cursor"]["area_movimento"]["x_desloc"])

                        cv2.rectangle(
                            imagem,
                            (int(largura * x1),
                             int(altura * config.VALUES["cursor"]["area_movimento"]["y_min"])),
                            (int(largura * x2),
                             int(altura * config.VALUES["cursor"]["area_movimento"]["y_max"])),
                            (200, 200, 200),
                            2
                        )

                    # Envia o quadro para a interface sem bloquear a thread da câmera.
                    self.quadro_camera.emit(imagem_rgb.copy())

        except Exception as erro:

            self.estado.emit(f"Erro: {erro}")
            print("Erro na thread:", erro)

        finally:

            if camera is not None:
                camera.release()

            if detector is not None:
                detector.close()

            self.estado.emit("Gestos desativados")


#* ==========================
#* INICIALIZAÇÃO
#* ==========================

def show_inicio():
    app = QApplication(sys.argv)

    widget = InitialInterface()
    widget.show()

    sys.exit(app.exec())

def boas_vindas():
    hora = datetime.now().time()
    noite = datetime.strptime("18:00:00", "%H:%M:%S").time()
    tarde = datetime.strptime("12:00:00", "%H:%M:%S").time()
    manha = datetime.strptime("5:00:00", "%H:%M:%S").time()

    if hora >= noite:
        vc.falar("Boa noite! Tudo pronto para começarmos, o que quer que eu faça?")
    elif hora < noite and hora >= tarde:
        vc.falar("Boa tarde! Hora do trabalho! O que faremos?")
    elif hora < tarde and hora >= manha:
        vc.falar("Bom dia! Espero que tenha dormido bem! Se precisar é só me chamar.")


def main():

    if config.PREFERENCES["primeira_vez"]:
        show_inicio()

    app = QApplication(sys.argv)
    gestos = Thread()
    janela = InterfaceApplication(voz_ativo, gestos_ativo, gestos)

    gestos.comando.connect(janela.adicionar_comando)
    gestos.estado.connect(janela.atualizar_estado_gestos)
    gestos.quadro_camera.connect(janela.atualizar_camera)

    ## inicia reconhecimento de voz
    threading.Thread(target=processar_audio, daemon=True).start()
    threading.Thread(target=iniciar_microfone, daemon=True).start()

    ## inicia reconhecimento de gestos
    gestos.start()
    janela.show()

    boas_vindas()


    ## encerramento organizado
    def encerrar_assistente():

        encerrar.set()
        voz_ativo.clear()
        gestos_ativo.clear()

        gestos.requestInterruption()
        gestos.wait()

    app.aboutToQuit.connect(encerrar_assistente)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
