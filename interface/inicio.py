import sys
from PySide6 import QtCore
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QStackedWidget,
    QApplication
)

from interface.initialConfig import InicialConfigurations, PaginaGradiente


class InitialInterface(QMainWindow):
    """Janela que controla a tela de boas-vindas e o fluxo inicial."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Seja bem-vindo")
        self.setFixedSize(800, 600)

        self.paginas = QStackedWidget()
        self.setCentralWidget(self.paginas)

        self.configuracoes = InicialConfigurations()
        self.welcome()

    def welcome(self):
        """Cria a tela de boas-vindas e monta o fluxo de configuração."""
        pagina = PaginaGradiente()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(50, 0, 50, 30)
        layout.setSpacing(0)

        texto = QLabel("Seu assistente pessoal,")
        texto.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        texto.setStyleSheet("""
            color: white;
            background: transparent;
            font-family: "Segoe UI";
            font-size: 28px;
            font-weight: 700;
        """)

        nome = QLabel("Mena")
        nome.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        nome.setStyleSheet("""
            color: white;
            background: transparent;
            font-family: "Verdana";
            font-size: 85px;
            font-weight: 700;
        """)

        botao = QPushButton("Começar")
        botao.setFixedSize(315, 60)
        botao.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        botao.setStyleSheet("""
            QPushButton {
                color: #080615;
                background-color: #C9D2DC;
                border: none;
                border-radius: 30px;
                font-family: "Segoe UI";
                font-size: 24px;
            }
            QPushButton:hover { background-color: #DCE4EA; }
            QPushButton:pressed { background-color: #AEBBC8; }
        """)

        layout.addStretch(10)
        layout.addWidget(texto)
        layout.addWidget(nome)
        layout.addStretch(10)
        layout.addWidget(botao, alignment=QtCore.Qt.AlignmentFlag.AlignHCenter)
        layout.addStretch(3)

        self.pagina_boas_vindas = pagina
        self.paginas.addWidget(pagina)

        self.montar_fluxo_configuracao()
        botao.clicked.connect(lambda: self.paginas.setCurrentIndex(1))

        return pagina

    def montar_fluxo_configuracao(self):
        """Adiciona as três páginas e conecta os botões de navegação."""
        self.pagina1 = self.configuracoes.page1()
        self.pagina2 = self.configuracoes.page2()
        self.pagina3 = self.configuracoes.page3()

        self.paginas.addWidget(self.pagina1)
        self.paginas.addWidget(self.pagina2)
        self.paginas.addWidget(self.pagina3)

        # Ao escolher uma voz, avança para as preferências.
        self.configuracoes.ao_escolher_voz = self.abrir_preferencias

        # Salvar avança para a tela final. A gravação no JSON será
        # implementada posteriormente, como combinado.
        self.configuracoes.botao_salvar.clicked.connect(self.finalizar_configuracao)

    def finalizar_configuracao(self):

        try:
            self.configuracoes.salvar_preferencias()

            self.abrir_pagina_final()

        except Exception as erro:
            print(f"Erro ao salvar configurações: {erro}")

    def abrir_preferencias(self):
        self.paginas.setCurrentWidget(self.pagina2)

    def abrir_pagina_final(self):
        self.paginas.setCurrentWidget(self.pagina3)

