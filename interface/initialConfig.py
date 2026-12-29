from PySide6 import QtCore, QtGui
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QUrl
from PySide6.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QCheckBox, QFrame)
from paths import resource_path, PREFERENCES_PATH, inicializar_preferencias
from pathlib import Path
import json

class PaginaGradiente(QWidget):
    """Widget base que pinta o gradiente de fundo usado no Mena."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(QtCore.Qt.WidgetAttribute.WA_StyledBackground, True)

    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        gradiente = QtGui.QLinearGradient(0, 0, self.width(), self.height())
        gradiente.setColorAt(0, QtGui.QColor("#080615"))
        gradiente.setColorAt(1, QtGui.QColor("#252044"))
        painter.fillRect(self.rect(), gradiente)


class InicialConfigurations:
    """Constrói as três páginas do assistente de configuração inicial."""

    def __init__(self):
        self.voz_selecionada = None
        self.vozes = ["John", "Cadu", "Diana", "Edie", "Helena", "Paul"]
        self.checkboxes = {}

        self.audio_output = QAudioOutput()
        self.player = QMediaPlayer()

        self.player.setAudioOutput(self.audio_output)

    def _estilo_titulo(self):
        return """
            color: white;
            font-family: "Segoe UI";
            font-size: 29px;
            font-weight: 700;
            background: transparent;
        """

    def _selecionar_voz(self, nome):
            """Registra a voz escolhida. A navegação é conectada em inicio.py."""
            self.voz_selecionada = nome
            if hasattr(self, "ao_escolher_voz"):
                self.ao_escolher_voz()

    def tocar_amostra(self, nome):
        caminho = resource_path("models", "voices", "samples", f"{nome}.wav")

        if not caminho.exists():
            print(f"Arquivo não encontrado: {caminho}")
            return

        self.player.stop()
        self.player.setSource(QUrl.fromLocalFile(str(caminho)))
        self.player.play()

    def salvar_preferencias(self):

        inicializar_preferencias()
        caminho = PREFERENCES_PATH

        with open(caminho, "r", encoding="utf-8") as arquivo:
            preferencias = json.load(arquivo)

        preferencias["voz"] = self.voz_selecionada.lower() + ".onnx"

        for chave, checkbox in self.checkboxes.items():
            preferencias[chave] = checkbox.isChecked()

        preferencias["primeira_vez"] = False

        with open(caminho, "w", encoding="utf-8") as arquivo:
            json.dump(preferencias, arquivo, indent=4, ensure_ascii=False)

    def page1(self):
        """Página de seleção de voz. Retorna um QWidget pronto."""
        pagina = PaginaGradiente()
        pagina.setObjectName("paginaVoz")

        layout_principal = QVBoxLayout(pagina)
        layout_principal.setContentsMargins(55, 20, 55, 10)
        layout_principal.setSpacing(0)

        titulo = QLabel("Vamos escolher sua voz preferida")
        titulo.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        titulo.setStyleSheet(self._estilo_titulo())
        layout_principal.addWidget(titulo)
        layout_principal.addSpacing(20)

        for nome in self.vozes:
            container = QFrame()
            container.setObjectName("voiceRow")
            container.setFixedHeight(60)

            linha = QHBoxLayout(container)
            linha.setContentsMargins(18, 4, 18, 4)
            linha.setSpacing(8)

            container.setStyleSheet("""
                QFrame#voiceRow {
                    background-color: #C9D2DC;
                    border-radius: 30px;
                }
            """)
            

            play = QPushButton("▶")
            play.setFixedSize(42, 48)
            play.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
            play.setToolTip(f"Reproduzir amostra da voz {nome}")
            play.clicked.connect(lambda checked=False, voz=nome: self.tocar_amostra(voz))
            play.setStyleSheet("""
                QPushButton {
                    color: #252A5B;
                    background: transparent;
                    border: none;
                    font-size: 30px;
                    font-family: "Segoe UI";
                }
                QPushButton:hover { color: #454D91; }
            """)

            onda = QLabel("▏▃▅▂▆█▃▅▂▇▃")
            onda.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
            onda.setFixedWidth(62)
            onda.setStyleSheet("""
                color: #252A5B;
                background: transparent;
                font-size: 19px;
                font-weight: 700;
            """)

            nome_voz = QLabel(nome)
            nome_voz.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
            nome_voz.setStyleSheet("""
                color: #252A5B;
                background: transparent;
                font-family: "Segoe UI";
                font-size: 32px;
                font-weight: 700;
            """)

            escolher = QPushButton("Escolher")
            escolher.setFixedSize(130, 46)
            escolher.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
            escolher.setObjectName("botaoEscolher")
            escolher.setStyleSheet("""
                QPushButton#botaoEscolher {
                    color: #C9D2DC;
                    background-color: #252A5B;
                    border: none;
                    border-radius: 26px;
                    font-family: "Segoe UI";
                    font-size: 23px;
                }

                QPushButton#botaoEscolher:hover {
                    background-color: #343B78;
                }

                QPushButton#botaoEscolher:pressed {
                    background-color: #191D45;
                }
            """)
            escolher.clicked.connect(lambda checked=False, voz=nome: self._selecionar_voz(voz))
            escolher.setAttribute(QtCore.Qt.WidgetAttribute.WA_StyledBackground, True)
            escolher.setAutoDefault(False)
            escolher.setDefault(False)

            linha.addWidget(play)
            linha.addWidget(onda)
            linha.addStretch(1)
            linha.addWidget(nome_voz, stretch=2)
            linha.addStretch(1)
            linha.addWidget(escolher)

            layout_principal.addWidget(container)
            layout_principal.addSpacing(18)

        observacao = QLabel("Você poderá mudar a voz mais tarde quando quiser")
        observacao.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        observacao.setStyleSheet("""
            color: white;
            background: transparent;
            font-family: "Segoe UI";
            font-size: 15px;
            font-weight: 600;
        """)
        layout_principal.addStretch(1)
        layout_principal.addWidget(observacao)

        self.pagina_voz = pagina
        return pagina

    def page2(self):
        """Página de preferências, com todas as opções marcadas inicialmente."""
        pagina = PaginaGradiente()
        pagina.setObjectName("paginaPreferencias")

        layout_principal = QVBoxLayout(pagina)
        layout_principal.setContentsMargins(40, 22, 40, 30)
        layout_principal.setSpacing(0)

        titulo = QLabel("Preferências do usuário")
        titulo.setAlignment(QtCore.Qt.AlignmentFlag.AlignHCenter)
        titulo.setStyleSheet(self._estilo_titulo())
        layout_principal.addWidget(titulo)
        layout_principal.addSpacing(54)

        opcoes = [
            ("auto_start_voz", "Iniciar comandos por voz automaticamente"),
            ("auto_start_gestos", "Iniciar os gestos automaticamente"),
            ("closeby_voz", "Fechar o programa por voz"),
        ]

        for chave, texto in opcoes:
            checkbox = QCheckBox(texto)
            checkbox.setChecked(True)
            checkbox.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
            checkbox.setStyleSheet("""
                QCheckBox {
                    color: white;
                    spacing: 24px;
                    font-family: "Segoe UI";
                    font-size: 25px;
                    font-weight: 600;
                }

                QCheckBox::indicator {
                    width: 38px;
                    height: 38px;
                }
            """)
            self.checkboxes[chave] = checkbox
            layout_principal.addWidget(checkbox)
            layout_principal.addSpacing(8)

        layout_principal.addStretch(1)

        self.botao_salvar = QPushButton("Salvar")
        self.botao_salvar.setFixedSize(312, 58)
        self.botao_salvar.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.botao_salvar.setStyleSheet("""
            QPushButton {
                color: #080615;
                background-color: #C9D2DC;
                border: none;
                border-radius: 29px;
                font-family: "Segoe UI";
                font-size: 26px;
            }
            QPushButton:hover { background-color: #DCE4EA; }
            QPushButton:pressed { background-color: #AEBBC8; }
        """)
        layout_principal.addWidget(
            self.botao_salvar,
            alignment=QtCore.Qt.AlignmentFlag.AlignHCenter
        )

        self.pagina_preferencias = pagina
        return pagina

    def page3(self):
        """Tela final informando que é necessário reiniciar o programa."""
        pagina = PaginaGradiente()
        pagina.setObjectName("paginaFinal")

        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(80, 35, 80, 35)

        titulo = QLabel("Tudo pronto para começar a usar!")
        titulo.setAlignment(QtCore.Qt.AlignmentFlag.AlignHCenter)
        titulo.setStyleSheet(self._estilo_titulo())
        layout.addWidget(titulo)

        mensagem = QLabel(
            "Feche e reabra o\n"
            "programa novamente\n"
            "para iniciar o seu\n"
            "assistente Mena."
        )
        mensagem.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        mensagem.setStyleSheet("""
            color: white;
            background: transparent;
            font-family: "Segoe UI";
            font-size: 43px;
            font-weight: 700;
        """)
        layout.addStretch(1)
        layout.addWidget(mensagem)
        layout.addStretch(2)

        self.pagina_final = pagina
        return pagina
