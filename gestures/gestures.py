import math
from config import VALUES   # * valores estão no arquivo config/values.json

def indicadorTocaPolegar(mao):

    distancia = math.dist(
        (mao[4].x, mao[4].y),
        (mao[8].x, mao[8].y)
    )

    if distancia < VALUES["dedos"]["dist-indicador-polegar"]:
        return True

    return False

def indicadorDown(mao):

    if mao[8].y > mao[7].y:
        return True

    return False

def indicadorUp(mao):

    if mao[8].y < mao[7].y:
        return True

    return False



def medioTocaPolegar(mao):

    distancia = math.dist(
        (mao[4].x, mao[4].y),
        (mao[12].x, mao[12].y)
    )

    if distancia < VALUES["dedos"]["dist-medio-polegar"]:
        return True

    return False

def medioDown(mao):

    if mao[12].y > mao[11].y:
        return True

    return False

def medioUp(mao):

    if mao[12].y > mao[11].y:
        return True

    return False



def anelarTocaPolegar(mao):

    distancia = math.dist(
        (mao[4].x, mao[4].y),
        (mao[16].x, mao[16].y)
    )

    if distancia < VALUES["dedos"]["dist-anelar-polegar"]:
        return True

    return False

def polegarTocaBaseAnelar(mao):

    distancia = math.dist(
        (mao[4].x, mao[4].y),
        (mao[14].x, mao[14].y)
    )
    
    if distancia < VALUES["dedos"]["dist-polegar-base_anelar"]:
        return True

    return False



def mindinhoUp(mao):
    
    if mao[20].y < mao[19].y:
        return True
    
    return False



def contar_dedos(mao, lado):

    dedos = 0

    if lado == "Left":
        if mao[4].x < mao[2].x:
            dedos += 1
    else:
        if mao[4].x > mao[2].x:
            dedos += 1

    pontas = [8, 12, 16, 20]
    articulacoes = [6, 10, 14, 18]

    for ponta, articulacao in zip(pontas, articulacoes):

        if mao[ponta].y < mao[articulacao].y:
            dedos += 1

    return dedos


