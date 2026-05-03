from Ferramentas import *
from Subtrair import subtrair
def dividir(bin1, bin2, precisao=10):
    """
    Divide bin1 por bin2 usando divisão longa binária.

    Passos:
      1. Normaliza as vírgulas (compensa diferença de casas fracionárias).
      2. Divisão longa: a cada passo "desce" um bit do dividendo para o
         resto acumulado. Se o divisor couber → quociente recebe '1' e
         subtrai; senão → quociente recebe '0'.
      3. Quando os bits do dividendo acabam, insere a vírgula no quociente
         e continua por 'precisao' casas extras com bits '0'.
    """
    if bin2.replace(",", "").replace("0", "") == "":
        raise ZeroDivisionError("Divisão por zero!")

    casas1 = len(bin1.split(",")[1]) if "," in bin1 else 0
    casas2 = len(bin2.split(",")[1]) if "," in bin2 else 0

    int_b1 = bin1.replace(",", "").lstrip("0") or "0"
    int_b2 = bin2.replace(",", "").lstrip("0") or "0"

    # Compensa diferença de casas fracionárias deslocando o dividendo
    if casas2 > casas1:
        int_b1 += "0" * (casas2 - casas1)
    elif casas1 > casas2:
        int_b2 += "0" * (casas1 - casas2)

    # ── Divisão longa ─────────────────────────────────────
    quociente       = ""
    resto           = "0"
    ponto_inserido  = False
    casas_geradas   = 0

    bits = list(int_b1)
    idx  = 0

    while True:
        # Busca o próximo bit do dividendo
        if idx < len(bits):
            proximo_bit = bits[idx]
            idx += 1
        else:
            # Dividendo esgotado → insere vírgula e "baixa zeros"
            if not ponto_inserido:
                quociente      += ","
                ponto_inserido  = True
            if casas_geradas >= precisao:
                break
            proximo_bit    = "0"
            casas_geradas += 1

        # "Desce" o bit para o resto
        resto = ("0" if resto == "0" else resto) + proximo_bit
        resto = resto.lstrip("0") or "0"

        if maior_ou_igual(resto, int_b2):   # divisor cabe?
            quociente += "1"
            resto      = subtrair(resto, int_b2)
        else:
            quociente += "0"

    # Limpa zeros desnecessários
    if "," in quociente:
        parte_int, parte_frac = quociente.split(",")
        parte_int  = parte_int.lstrip("0")  or "0"
        parte_frac = parte_frac.rstrip("0") or "0"
        if parte_frac == "0":
            return parte_int
        return parte_int + "," + parte_frac

    return quociente.lstrip("0") or "0"