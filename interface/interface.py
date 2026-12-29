from interface.initialConfig import PaginaGradiente
from PySide6 import QtCore, QtGui
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QPushButton,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QSizePolicy,
    QScrollArea,
    QGraphicsOpacityEffect,
    QCheckBox,
    QStackedWidget,
    QMessageBox,
)
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QUrl
from paths import resource_path, PREFERENCES_PATH
from pathlib import Path
import json
import config

class InterfaceApplication(QMainWindow):

    def __init__(self, voz_ativo, gestos_ativo, thread_gestos):
        super().__init__()

        self.voz_ativo = voz_ativo
        self.gestos_ativo = gestos_ativo
        self.thread_gestos = thread_gestos
        self.historico = []
        self.imagem_camera = None
        self.linhas_historico = []

        self.setWindowTitle("Mena Assistant")
        self.setFixedSize(800, 600)

        self.paginas = QStackedWidget()
        self.pagina = PaginaGradiente()
        self.paginas.addWidget(self.pagina)
        self.setCentralWidget(self.paginas)

        self.audio_output = QAudioOutput(self)
        self.player = QMediaPlayer(self)
        self.player.setAudioOutput(self.audio_output)

        self.montar_interface()
        self.montar_pagina_configuracoes()
        self.atualizar_estados()

    def montar_interface(self):
        layout_principal = QVBoxLayout(self.pagina)
        layout_principal.setContentsMargins(0, 0, 0, 12)
        layout_principal.setSpacing(0)

        # Cabeçalho
        cabecalho = QFrame()
        cabecalho.setFixedHeight(50)
        cabecalho.setStyleSheet("background-color: #252044;")
        layout_cabecalho = QHBoxLayout(cabecalho)
        layout_cabecalho.setContentsMargins(14, 0, 18, 0)

        titulo = QLabel("Mena Assistant")
        titulo.setStyleSheet("color: white; font: bold 27px 'Segoe UI';")

        self.indicador_geral = QLabel("●")
        self.texto_geral = QLabel("Funcionando")
        self.texto_geral.setStyleSheet("color: white; font: bold 16px 'Segoe UI';")

        estado_geral = QHBoxLayout()
        estado_geral.setSpacing(9)
        estado_geral.addWidget(self.indicador_geral)
        estado_geral.addWidget(self.texto_geral)

        layout_cabecalho.addWidget(titulo)
        layout_cabecalho.addStretch()
        layout_cabecalho.addLayout(estado_geral)
        layout_principal.addWidget(cabecalho)

        # Área dos controles e da câmera
        area_superior = QWidget()
        layout_superior = QHBoxLayout(area_superior)
        layout_superior.setContentsMargins(14, 17, 25, 12)
        layout_superior.setSpacing(28)

        coluna_controles = QVBoxLayout()
        coluna_controles.setContentsMargins(0, 0, 0, 0)
        coluna_controles.setSpacing(15)
        coluna_controles.setAlignment(QtCore.Qt.AlignTop | QtCore.Qt.AlignLeft)

        linha_gestos = QHBoxLayout()
        self.botao_gestos = QPushButton()
        self.botao_gestos.setFixedSize(122, 48)
        self.botao_gestos.clicked.connect(self.alternar_gestos)
        self.indicador_gestos = QLabel("●")
        self.indicador_gestos.setFixedWidth(30)
        self.indicador_gestos.setAlignment(QtCore.Qt.AlignCenter)
        self.indicador_gestos.setStyleSheet("font-size: 21px;")
        linha_gestos.addWidget(self.botao_gestos)
        linha_gestos.addSpacing(8)
        linha_gestos.addWidget(self.indicador_gestos)

        linha_voz = QHBoxLayout()
        self.botao_voz = QPushButton()
        self.botao_voz.setFixedSize(122, 48)
        self.botao_voz.clicked.connect(self.alternar_voz)
        self.indicador_voz = QLabel("●")
        self.indicador_voz.setFixedWidth(30)
        self.indicador_voz.setAlignment(QtCore.Qt.AlignCenter)
        self.indicador_voz.setStyleSheet("font-size: 21px;")
        linha_voz.addWidget(self.botao_voz)
        linha_voz.addSpacing(8)
        linha_voz.addWidget(self.indicador_voz)

        coluna_controles.addLayout(linha_gestos)
        coluna_controles.addLayout(linha_voz)

        self.botao_encerrar = QPushButton("Encerrar")
        self.botao_encerrar.setFixedSize(122, 44)
        self.botao_encerrar.clicked.connect(self.close)
        self.botao_encerrar.setStyleSheet("""
            QPushButton {
                background-color: #ff1010;
                color: white;
                border: none;
                border-radius: 20px;
                font: 14px 'Segoe UI';
            }
            QPushButton:hover { background-color: #d90000; }
        """)
        coluna_controles.addSpacing(10)
        coluna_controles.addWidget(self.botao_encerrar)
        coluna_controles.addStretch()

        self.tela_camera = QLabel("Câmera desativada")
        self.tela_camera.setMinimumSize(430, 280)
        self.tela_camera.setAlignment(QtCore.Qt.AlignCenter)
        self.tela_camera.setWordWrap(True)
        self.tela_camera.setStyleSheet(
            "background-color: #cbd5dc; color: #171421; "
            "font: 20px 'Segoe UI'; border: none;"
        )
        self.tela_camera.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        layout_superior.addLayout(coluna_controles, 0)
        layout_superior.addWidget(self.tela_camera, 1)
        layout_principal.addWidget(area_superior, 3)

        # Histórico e configurações
        rodape = QWidget()
        layout_rodape = QHBoxLayout(rodape)
        layout_rodape.setContentsMargins(8, 0, 12, 0)
        layout_rodape.setSpacing(12)

        coluna_historico = QVBoxLayout()
        coluna_historico.setSpacing(4)

        titulo_historico = QLabel("Histórico")
        titulo_historico.setStyleSheet(
            "color: white; font: bold 17px 'Segoe UI'; "
            "border-bottom: 3px solid white; padding-bottom: 2px;"
        )

        self.area_historico = QScrollArea()
        self.area_historico.setWidgetResizable(True)
        self.area_historico.setFrameShape(QFrame.NoFrame)
        self.area_historico.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.area_historico.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAsNeeded)
        self.area_historico.setStyleSheet("background: transparent; border: none;")

        self.conteudo_historico = QWidget()
        self.layout_historico = QVBoxLayout(self.conteudo_historico)
        self.layout_historico.setContentsMargins(0, 0, 4, 0)
        self.layout_historico.setSpacing(1)
        self.layout_historico.setAlignment(QtCore.Qt.AlignTop)
        self.area_historico.setWidget(self.conteudo_historico)

        coluna_historico.addWidget(titulo_historico)
        coluna_historico.addWidget(self.area_historico, 1)

        self.botao_configuracoes = QPushButton("⚙")
        self.botao_configuracoes.setFixedSize(42, 42)
        self.botao_configuracoes.setToolTip("Configurações")
        self.botao_configuracoes.clicked.connect(self.abrir_configuracoes)
        self.botao_configuracoes.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: #cbd5dc;
                border: none;
                font: 30px 'Segoe UI Symbol';
            }
            QPushButton:hover { color: white; }
        """)

        layout_rodape.addLayout(coluna_historico, 1)
        layout_rodape.addWidget(self.botao_configuracoes, 0, QtCore.Qt.AlignTop)
        layout_principal.addWidget(rodape, 2)

        self.setStyleSheet("""
            QWidget { font-family: 'Segoe UI'; }
            QPushButton {
                background-color: #dce5e8;
                color: #171421;
                border: none;
                border-radius: 19px;
                font: 14px 'Segoe UI';
                padding: 4px;
            }
            QPushButton:hover { background-color: #ffffff; }
        """)

    def atualizar_estados(self):
        self.botao_voz.setText(
            "Desativar comandos\nde voz" if self.voz_ativo.is_set()
            else "Ativar comandos\nde voz"
        )
        self.botao_gestos.setText(
            "Desativar gestos" if self.gestos_ativo.is_set()
            else "Ativar gestos"
        )

        self.indicador_voz.setStyleSheet(
            f"color: {'#39ff14' if self.voz_ativo.is_set() else '#ff1010'}; font-size: 21px;"
        )
        self.indicador_gestos.setStyleSheet(
            f"color: {'#39ff14' if self.gestos_ativo.is_set() else '#ff1010'}; font-size: 21px;"
        )

        funcionando = self.voz_ativo.is_set() or self.gestos_ativo.is_set()
        cor = "#39ff14" if funcionando else "#ff1010"
        self.indicador_geral.setStyleSheet(f"color: {cor}; font-size: 21px;")
        self.texto_geral.setText("Funcionando" if funcionando else "Desativado")

    def alternar_voz(self):
        if self.voz_ativo.is_set():
            self.voz_ativo.clear()
        else:
            self.voz_ativo.set()
        self.atualizar_estados()

    def alternar_gestos(self):
        if self.gestos_ativo.is_set():
            self.gestos_ativo.clear()
            self.tela_camera.setPixmap(QtGui.QPixmap())
            self.tela_camera.setText("Câmera desativada")
        else:
            self.gestos_ativo.set()
            self.tela_camera.setText("Iniciando câmera...")
        self.atualizar_estados()

    def abrir_configuracoes(self):
        self.carregar_valores_configuracoes()
        self.paginas.setCurrentWidget(self.pagina_configuracoes)

    def montar_pagina_configuracoes(self):
        self.pagina_configuracoes = PaginaGradiente()
        layout = QVBoxLayout(self.pagina_configuracoes)
        layout.setContentsMargins(38, 12, 20, 28)
        layout.setSpacing(0)

        # Cabeçalho da página
        cabecalho = QHBoxLayout()
        self.botao_voltar_config = QPushButton("Voltar")
        self.botao_voltar_config.setFixedSize(105, 40)
        self.botao_voltar_config.clicked.connect(
            lambda: self.paginas.setCurrentWidget(self.pagina)
        )

        titulo = QLabel("Configurações")
        titulo.setAlignment(QtCore.Qt.AlignCenter)
        titulo.setStyleSheet(
            "color: white; font: bold 23px 'Segoe UI'; background: transparent;"
        )

        self.botao_salvar_config = QPushButton("Salvar")
        self.botao_salvar_config.setFixedSize(105, 40)
        self.botao_salvar_config.clicked.connect(self.salvar_preferencias)

        cabecalho.addWidget(self.botao_voltar_config)
        cabecalho.addStretch()
        cabecalho.addWidget(titulo)
        cabecalho.addStretch()
        cabecalho.addWidget(self.botao_salvar_config)
        layout.addLayout(cabecalho)
        layout.addSpacing(34)

        estilo_checkbox = """
            QCheckBox {
                color: white;
                spacing: 12px;
                font: bold 17px 'Segoe UI';
                background: transparent;
            }
            QCheckBox::indicator {
                width: 28px;
                height: 28px;
            }
        """

        self.checkboxes_config = {}
        opcoes = [
            ("auto_start_voz", "Iniciar comandos por voz automaticamente"),
            ("auto_start_gestos", "Iniciar os gestos automaticamente"),
            ("closeby_voz", "Fechar o programa por voz"),
        ]

        for chave, texto in opcoes:
            checkbox = QCheckBox(texto)
            checkbox.setStyleSheet(estilo_checkbox)
            checkbox.setCursor(QtCore.Qt.PointingHandCursor)
            self.checkboxes_config[chave] = checkbox
            layout.addWidget(checkbox)
            layout.addSpacing(7)

        layout.addSpacing(18)

        titulo_voz = QLabel("Alterar voz")
        titulo_voz.setStyleSheet(
            "color: white; font: bold 17px 'Segoe UI'; background: transparent;"
        )
        layout.addWidget(titulo_voz)
        layout.addSpacing(12)

        area_voz = QHBoxLayout()
        grade_vozes = QVBoxLayout()
        grade_vozes.setSpacing(12)

        self.vozes_disponiveis = ["John", "Cadu", "Diana", "Edie", "Helena", "Paul"]
        self.botoes_vozes = {}

        for inicio in (0, 3):
            linha = QHBoxLayout()
            linha.setSpacing(12)
            for nome in self.vozes_disponiveis[inicio:inicio + 3]:
                botao = QPushButton(nome)
                botao.setFixedSize(105, 42)
                botao.setCursor(QtCore.Qt.PointingHandCursor)
                botao.clicked.connect(
                    lambda checked=False, voz=nome: self.selecionar_voz(voz)
                )
                self.botoes_vozes[nome] = botao
                linha.addWidget(botao)
            grade_vozes.addLayout(linha)

        area_voz.addLayout(grade_vozes)

        coluna_amostra = QVBoxLayout()
        coluna_amostra.addStretch()
        self.botao_play_voz = QPushButton("▶")
        self.botao_play_voz.setFixedSize(58, 58)
        self.botao_play_voz.setStyleSheet("""
            QPushButton {
                color: #252A5B;
                background: transparent;
                border: none;
                font: 42px 'Segoe UI';
            }
            QPushButton:hover { color: #555B9A; }
        """)
        self.botao_play_voz.clicked.connect(self.tocar_amostra)
        coluna_amostra.addWidget(self.botao_play_voz, alignment=QtCore.Qt.AlignCenter)

        self.texto_amostra = QLabel("Tocar amostra da\nvoz selecionada")
        self.texto_amostra.setStyleSheet(
            "color: white; font: 15px 'Segoe UI'; background: transparent;"
        )
        self.texto_amostra.setAlignment(QtCore.Qt.AlignCenter)
        coluna_amostra.addWidget(self.texto_amostra)
        coluna_amostra.addStretch()
        area_voz.addLayout(coluna_amostra, 1)
        layout.addLayout(area_voz)

        layout.addStretch()

        aviso = QLabel(
            "*Para alterar a voz usada, salve as configurações e "
            "reinicie o programa."
        )
        aviso.setWordWrap(True)
        aviso.setStyleSheet(
            "color: #ff4545; font: 15px 'Segoe UI'; background: transparent;"
        )
        layout.addWidget(aviso)

        self.pagina_configuracoes.setStyleSheet("""
            QWidget { font-family: 'Segoe UI'; }
            QPushButton {
                color: #080615;
                background-color: #dce5e8;
                border: none;
                border-radius: 20px;
                font: 17px 'Segoe UI';
            }
            QPushButton:hover { background-color: white; }
        """)

        self.paginas.addWidget(self.pagina_configuracoes)
        self.carregar_valores_configuracoes()

    def carregar_valores_configuracoes(self):
        preferencias = config.PREFERENCES

        for chave, checkbox in self.checkboxes_config.items():
            checkbox.setChecked(bool(preferencias.get(chave, False)))

        arquivo_voz = preferencias.get("voz", "john.onnx")
        self.voz_selecionada = Path(arquivo_voz).stem.capitalize()
        if self.voz_selecionada not in self.vozes_disponiveis:
            self.voz_selecionada = "John"

        self.atualizar_botoes_vozes()

    def selecionar_voz(self, nome):
        self.voz_selecionada = nome
        self.atualizar_botoes_vozes()

    def atualizar_botoes_vozes(self):
        for nome, botao in self.botoes_vozes.items():
            if nome == self.voz_selecionada:
                botao.setStyleSheet(
                    "background-color: #7775B8; color: white; "
                    "border: 2px solid white; border-radius: 21px; "
                    "font: 17px 'Segoe UI';"
                )
            else:
                botao.setStyleSheet(
                    "background-color: #dce5e8; color: #080615; "
                    "border: none; border-radius: 21px; "
                    "font: 17px 'Segoe UI';"
                )

    def tocar_amostra(self):
        caminho = resource_path("models", "voices", "samples", f"{self.voz_selecionada}.wav")

        if not caminho.exists():
            QMessageBox.warning(
                self, "Amostra não encontrada",
                f"Não foi possível encontrar o arquivo:\n{caminho}"
            )
            return

        self.player.stop()
        self.player.setSource(QUrl.fromLocalFile(str(caminho)))
        self.player.play()

    def salvar_preferencias(self):
        caminho = PREFERENCES_PATH

        try:
            with open(caminho, "r", encoding="utf-8") as arquivo:
                preferencias = json.load(arquivo)

            for chave, checkbox in self.checkboxes_config.items():
                preferencias[chave] = checkbox.isChecked()

            preferencias["voz"] = self.voz_selecionada.lower() + ".onnx"

            with open(caminho, "w", encoding="utf-8") as arquivo:
                json.dump(preferencias, arquivo, indent=4, ensure_ascii=False)

            # Recarrega as preferências.
            config.PREFERENCES = config.carregar_preferencias()

            # Carrega a nova voz.
            config.Voice = config.PiperVoice.load(str(resource_path("models", "voices", config.PREFERENCES["voz"])))

            QMessageBox.information(self, "Configurações salvas", "As configurações foram salvas com sucesso.")

            self.paginas.setCurrentWidget(self.pagina)

        except Exception as erro:
            QMessageBox.critical(self, "Erro ao salvar", f"Não foi possível salvar as configurações:\n{erro}")

    @QtCore.Slot(str)
    def adicionar_comando(self, comando):
        self.historico.append(comando)

        # Recria as linhas para aplicar uma opacidade gradual aos comandos antigos.
        while self.layout_historico.count():
            item = self.layout_historico.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        total = len(self.historico)
        for indice, texto in enumerate(self.historico):
            linha = QLabel(texto)
            linha.setAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
            linha.setStyleSheet("color: white; font: 16px 'Segoe UI';")

            # Comandos antigos ficam mais transparentes; o mais recente fica nítido.
            opacidade = 0.18 + (0.82 * (indice + 1) / total)
            efeito = QGraphicsOpacityEffect(linha)
            efeito.setOpacity(opacidade)
            linha.setGraphicsEffect(efeito)

            self.layout_historico.addWidget(linha)

        barra = self.area_historico.verticalScrollBar()
        barra.setValue(barra.maximum())

    @QtCore.Slot(object)
    def atualizar_camera(self, imagem):
        self.imagem_camera = QtGui.QImage(
            imagem.data, imagem.shape[1], imagem.shape[0], imagem.strides[0],
            QtGui.QImage.Format_RGB888
        ).copy()
        self._mostrar_imagem_camera()

    def _mostrar_imagem_camera(self):
        if self.imagem_camera is None:
            return
        tamanho = self.tela_camera.size()
        pixmap = QtGui.QPixmap.fromImage(self.imagem_camera).scaled(
            tamanho, QtCore.Qt.KeepAspectRatioByExpanding,
            QtCore.Qt.SmoothTransformation
        )
        x = max(0, (pixmap.width() - tamanho.width()) // 2)
        y = max(0, (pixmap.height() - tamanho.height()) // 2)
        self.tela_camera.setPixmap(pixmap.copy(x, y, tamanho.width(), tamanho.height()))

    @QtCore.Slot(str)
    def atualizar_estado_gestos(self, estado):
        if estado == "Seu computador não possui Webcam. Não é possível usar os gestos.":
            self.tela_camera.setPixmap(QtGui.QPixmap())
            self.tela_camera.setText(estado)
        elif estado == "Gestos desativados":
            self.imagem_camera = None
            self.tela_camera.setPixmap(QtGui.QPixmap())
            self.tela_camera.setText("Câmera desativada")
        elif estado.startswith("Erro:"):
            self.tela_camera.setPixmap(QtGui.QPixmap())
            self.tela_camera.setText(estado)
