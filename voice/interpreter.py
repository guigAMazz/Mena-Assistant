import unicodedata
from voice.voice import falar
from config import PREFERENCES, MODOS
import voice.executer as exe

comandos = { ## palavras que direcionam ao mesmo comando. não colocar acentos ou caracteres especiais
    #. APPS
    "abrir": ["abrir", "abre", "abra"],
    "fechar": ["fechar", "feche", "fecha"],
    "pesquisar": ["pesquis"],

    #. JANELAS ABERTAS
    "trocar": ["trocar", "troque", "troca"],
    "minimizar": ["minimiz"],
    "maximizar": ["maximiz"],

    #. SISTEMA
    "aumentar": ["aument"],
    "diminuir": ["diminu"],
    "silenciar": ["silenci"],

    #. INFORMAÇÕES
    "hora": ["hora", "horario", "horas"],

    #. MODOS
    "digitar": ["digita"],
    "apresentar": ["apresenta"],
    "normal": ["normal", "cursor"],

    "encerrar": ["encerr"],
}



def normalizar(texto):
    texto = texto.lower().strip()

    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")

    return texto

def identificar_comando(texto):

    for comando, palavras in comandos.items():

        if any(palavra in texto for palavra in palavras):
            return comando

    return None

def identificar_modo(texto):

    for modo, palavras in MODOS.items():
    
        if any(palavra in texto for palavra in palavras):
            return modo

    return None





def interpretar(frase):

    frase = normalizar(frase)
    comando = identificar_comando(frase)

    if MODOS["digitacao"]: exe.digitar(frase)

    if "modo" in frase or "moda" in frase:
        
        if comando == "digitar": 
            falar("O modo digitação foi iniciado. Selecione onde digitar e comece a falar")
            for modo in MODOS: MODOS[modo] = False
            MODOS["digitacao"] = True

        if comando == "apresentar": 
            falar("O modo apresentação foi iniciado. Use os gestos para controlar as páginas da sua apresentação")
            for modo in MODOS: MODOS[modo] = False
            MODOS["apresentacao"] = True

        if comando == "normal":
            falar("Voltando ao modo normal")
            for modo in MODOS: MODOS[modo] = False


    elif comando == "abrir": exe.abrir_aplicativo(frase)
    elif comando == "pesquisar":
        termo = frase.split(maxsplit=1)[1]
        exe.pesquisar(termo)
        
    elif comando == "trocar":    exe.trocar_janela()
    elif comando == "minimizar": exe.min_janela()
    elif comando == "maximizar": exe.max_janela()
    elif comando == "fechar":    exe.fechar_janela()

    elif comando == "aumentar": exe.aumentar_volume()
    elif comando == "diminuir": exe.diminuir_volume()
    elif comando == "silenciar": exe.silenciar()

    elif comando == "hora": exe.informar_hora() 


    elif comando == "encerrar":
        if PREFERENCES["closeby_voz"]:
            return False
        else:
            falar("Fechar o programa por voz está desativado. Se quiser ativar, vá nas configurações do assistente e ative a opção ou encerre o programa pelo botão 'encerrar' na tela do assistente.")
            
    return True