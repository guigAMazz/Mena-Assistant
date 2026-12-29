import pyautogui as gui
import time
import gestures.gestures as gests
from config import VALUES, MODOS   # * valores estão no arquivo config/values.json

posicao_atual = None
aumento = 0

indicador_anterior = False
medio_anterior = False
anelar_anterior = False
arrastando = False


def mover_cursor(x, y, lado, suavizacao=VALUES["cursor"]["suavizacao"]):

    x_min = VALUES["cursor"]["area_movimento"]["x_min"]  
    x_max = VALUES["cursor"]["area_movimento"]["x_max"]
    y_min = VALUES["cursor"]["area_movimento"]["y_min"]  
    y_max = VALUES["cursor"]["area_movimento"]["y_max"]
    x_desloc = VALUES["cursor"]["area_movimento"]["x_desloc"]  
    y_desloc = VALUES["cursor"]["area_movimento"]["y_desloc"]

    if lado == "Left":
        x_min += x_desloc
        x_max += x_desloc
    else:
        x_min -= x_desloc
        x_max -= x_desloc
    
    x = max(x_min, min(x, x_max))
    y = max(y_min, min(y, y_max))

    x = (x - x_min) / (x_max - x_min)
    y = (y - y_min) / (y_max - y_min)

    x = max(0.0, min(1.0, x))
    y = max(0.0, min(1.0, y))

    global posicao_atual

    if posicao_atual is None:
        posicao_atual = [x, y]

    posicao_atual[0] += (x - posicao_atual[0]) * suavizacao
    posicao_atual[1] += (y - posicao_atual[1]) * suavizacao

    largura, altura = gui.size()

    gui.moveTo(posicao_atual[0] * largura, posicao_atual[1] * altura)

def rolarUp(): 
    global aumento

    inicial = VALUES["cursor"]["rolagem"]["velocidade_inicial"]
    incremento = VALUES["cursor"]["rolagem"]["incremento"]
    max = VALUES["cursor"]["rolagem"]["velocidade_max"]

    velocidade = min(inicial + aumento, max)
    gui.scroll(velocidade)

    aumento = min(aumento + incremento, max - inicial)

def rolarDown(): 
    global aumento
    
    inicial = VALUES["cursor"]["rolagem"]["velocidade_inicial"]
    incremento = VALUES["cursor"]["rolagem"]["incremento"]
    max = VALUES["cursor"]["rolagem"]["velocidade_max"]

    velocidade = min(inicial + aumento, max)
    gui.scroll(-velocidade)

    aumento = min(aumento + incremento, max - inicial)
    
def resetar_rolagem(): global aumento; aumento = 0

def cliqueEsquerdo(): gui.leftClick()
def cliqueDireito():  gui.rightClick()
def cliqueDuplo():    gui.doubleClick()




def modoApresentacao(mao):
    if gests.mindinhoUp(mao): gui.press("right")
    if gests.indicadorUp(mao): gui.press("left")

    time.sleep(0.5)



def main(mao, lado):

    global indicador_anterior, medio_anterior, anelar_anterior, arrastando

    indicador = gests.indicadorTocaPolegar(mao)
    medio = gests.medioTocaPolegar(mao)
    anelar = gests.anelarTocaPolegar(mao)
    base_anelar = gests.polegarTocaBaseAnelar(mao)

    if MODOS["apresentacao"]: modoApresentacao(mao)

    elif indicador and medio:  ## se indicador e médio tocam, arrasto

        if not arrastando:
            gui.mouseDown(button="left")
            arrastando = True

        mover_cursor(mao[8].x, mao[8].y, lado)

    else:                   ## senão indicador e médio tocam, movimento e clique

        if arrastando:
            gui.mouseUp(button="left")
            arrastando = False

        if base_anelar:
            if gests.indicadorDown(mao): rolarDown()
            elif gests.medioDown(mao):   rolarUp()
            else:                        resetar_rolagem()

        elif not indicador and not medio:
            mover_cursor(mao[8].x, mao[8].y, lado)

        elif indicador and not medio and not indicador_anterior:
            cliqueEsquerdo()

        elif medio and not indicador and not medio_anterior:
            cliqueDireito()

        if anelar and not anelar_anterior:
            cliqueDuplo()

    indicador_anterior = indicador
    medio_anterior = medio
    anelar_anterior = anelar



