from Ferramentas import *
def somar(bin1, bin2):
    """
    Soma dois binários com vírgula.
    Percorre da direita para a esquerda mantendo o carry (vai-um).
    """
    bin1, bin2 = alinhar(bin1, bin2)

    resultado = ""
    carry     = "0"

    i = len(bin1) - 1
    while i >= 0:
        b1 = bin1[i]
        b2 = bin2[i]

        if b1 == ",":
            resultado = "," + resultado
        else:
            if b1 == "0" and b2 == "0":
                if carry == "0": bit_atual = "0"; carry = "0"
                else:            bit_atual = "1"; carry = "0"

            elif (b1 == "1" and b2 == "0") or (b1 == "0" and b2 == "1"):
                if carry == "0": bit_atual = "1"; carry = "0"
                else:            bit_atual = "0"; carry = "1"

            elif b1 == "1" and b2 == "1":
                if carry == "0": bit_atual = "0"; carry = "1"
                else:            bit_atual = "1"; carry = "1"

            resultado = bit_atual + resultado

        i -= 1

    if carry == "1":
        resultado = "1" + resultado

    return resultado