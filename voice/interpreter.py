import unicodedata
from voice.voice import falar
from config import PREFERENCES
import voice.executer as exe

comandos = { ## palavras que direcionam ao mesmo comando. não colocar acentos ou caracteres especiais
    #. APPS
    "abrir": ["abrir", "abre", "abra"],
    "pesquisar": ["pesquisar", "pesquise", "pesquisa"],

    #. JANELAS ABERTAS
    "trocar": ["trocar", "troque", "troca"],
    "minimizar": ["minimizar", "minimize", "minimiza"],
    "maximizar": ["maximizar", "maximize", "maximiza"],
    "fechar": ["fechar", "feche", "fecha"],

    #. ÁUDIO
    "aumentar": ["aumentar", "aumente", "aumenta"],
    "diminuir": ["diminuir", "diminui", "diminua"],
    "silenciar": ["silenciar", "silencie", "silencia"],

    #. SISTEMA
    "hora": ["hora", "horario", "horas"],

    #. MODOS
    "digitar": ["digitar", "digitacao"],
    "normal": ["sair", "normal"],

    "encerrar": ["encerrar", "encerre", "encerra"],
}

modos = {
    "modoDigitacao": False
}



def normalizar(texto):
    texto = texto.lower().strip()

    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")

    return texto

def identificar_comando(texto):

    for comando, palavras in comandos.items():

        if any(palavra in texto.split() for palavra in palavras):
            return comando

    return None

def identificar_modo(texto):

    for modo, palavras in modos.items():
    
        if any(palavra in texto.split() for palavra in palavras):
            return modo

    return None





def interpretar(frase):

    frase = normalizar(frase)
    comando = identificar_comando(frase)

    if modos["modoDigitacao"]: exe.digitar(frase)

    if "modo" in frase or "moda" in frase:
        
        if comando == "digitar": 
            falar("O modo digitação foi iniciado. Selecione onde digitar e comece a falar")
            modos["modoDigitacao"] = True

        if comando == "normal":
            falar("Voltando ao modo normal")
            for modo in modos: modos[modo] = False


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