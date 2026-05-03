from Ferramentas import *
from Somar import somar

def multiplicar(bin1, bin2):
    """
    Multiplica dois binários com vírgula.

    Passos:
      1. Conta casas fracionárias totais (frac1 + frac2).
      2. Remove as vírgulas → trata como inteiros binários.
      3. Multiplicação inteira bit a bit :
         para cada bit '1' do multiplicador, desloca o multiplicando
         e acumula com soma binária.
      4. Reinsere a vírgula na posição correta.
    """
    casas1 = len(bin1.split(",")[1]) if "," in bin1 else 0
    casas2 = len(bin2.split(",")[1]) if "," in bin2 else 0
    casas  = casas1 + casas2         # casas fracionárias do produto

    int_b1 = bin1.replace(",", "")
    int_b2 = bin2.replace(",", "")

    produto = "0"
    for i in range(len(int_b2) - 1, -1, -1):
        if int_b2[i] == "1":
            desloc  = len(int_b2) - 1 - i   # posição do bit (potência de 2)
            parcela = int_b1 + "0" * desloc  # shift left
            produto = somar(produto, parcela)

    # Reinsere vírgula
    if casas > 0:
        produto   = produto.zfill(casas + 1)
        resultado = produto[:-casas] + "," + produto[-casas:]
        parte_int, parte_frac = resultado.split(",")
        parte_int  = parte_int.lstrip("0")  or "0"
        parte_frac = parte_frac.rstrip("0") or "0"
        if parte_frac == "0":
            return parte_int
        return parte_int + "," + parte_frac

    return produto.lstrip("0") or "0"