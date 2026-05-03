from Ferramentas import *

def subtrair(bin1, bin2):
    """
    Subtrai bin2 de bin1 bit a bit com borrow (empresta-um).
    Se bin2 > bin1 o resultado sai com '-' na frente.
    """
    negativo = not maior_ou_igual(bin1, bin2)
    if negativo:
        bin1, bin2 = bin2, bin1      # subtrai sempre o menor do maior

    bin1, bin2 = alinhar(bin1, bin2)

    resultado = ""
    borrow    = 0

    i = len(bin1) - 1
    while i >= 0:
        b1 = bin1[i]
        b2 = bin2[i]

        if b1 == ",":
            resultado = "," + resultado
        else:
            d1 = int(b1) - borrow    # aplica borrow vindo da direita
            d2 = int(b2)

            if d1 >= d2:             # subtração normal
                resultado = str(d1 - d2) + resultado
                borrow    = 0
            else:                    # precisa emprestar
                resultado = str(d1 + 2 - d2) + resultado
                borrow    = 1

        i -= 1

    # Remove zeros desnecessários mantendo ao menos "0" antes da vírgula
    if "," in resultado:
        parte_int, parte_frac = resultado.split(",")
        parte_int = parte_int.lstrip("0") or "0"
        resultado = parte_int + "," + parte_frac
    else:
        resultado = resultado.lstrip("0") or "0"

    return ("-" + resultado) if negativo else resultado