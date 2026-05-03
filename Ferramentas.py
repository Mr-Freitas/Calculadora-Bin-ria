


def Decimal_Binario(num): #Função que converte um número Decimal para binario 
    precisao = 10
    
    inteiro = int(num)
    fracao = num - inteiro 
    
    binario_Int = "" #Definido com string para poder usar a classe str, assim não preciso inverter o número no final  
    binario_Fracao = ""

    if inteiro == 0: binario_Int = "0" # se o Decimal for 0 já define o binário como 0 tmb 
    
    while inteiro > 0:
        binario_Int = str(inteiro % 2 ) + binario_Int
        inteiro //= 2    
    
    while fracao > 0 and len(binario_Fracao) < precisao:
        fracao *= 2
        bit = int(fracao)
        binario_Fracao += str(bit)
        fracao -=(bit)             
    
    
    
    
    return binario_Int + (","+binario_Fracao if binario_Fracao else "") # Se o Binário Fracionário for vazio/ nulo ele concatena vazio ao inteiro
       
def alinhar(bin1, bin2):
    """
    Garante que bin1 e bin2 tenham o mesmo comprimento,
    preenchendo zeros à esquerda (inteiro) e à direita (fração).

        111,10   →   0111,100
         10,001  →   0010,001
    """
    if "," in bin1: int1, frac1 = bin1.split(",")
    else:           int1, frac1 = bin1, ""

    if "," in bin2: int2, frac2 = bin2.split(",")
    else:           int2, frac2 = bin2, ""

    max_int  = max(len(int1),  len(int2))
    max_frac = max(len(frac1), len(frac2))

    int1  = int1.zfill(max_int);   int2  = int2.zfill(max_int)
    frac1 = frac1.ljust(max_frac, "0")
    frac2 = frac2.ljust(max_frac, "0")

    if max_frac > 0:
        return int1 + "," + frac1, int2 + "," + frac2
    return int1, int2

def maior_ou_igual(bin1, bin2):
    """Retorna True se |bin1| >= |bin2| (compara magnitudes)."""
    b1, b2 = alinhar(bin1, bin2)
    return b1.replace(",", "") >= b2.replace(",", "")

def Binario_Decimal(bin_str):
    """Converte binário com vírgula de volta para decimal."""
    neg = bin_str.startswith("-")
    b   = bin_str.lstrip("-")
    if "," in b: parte_int, parte_frac = b.split(",")
    else:        parte_int, parte_frac = b, ""
    valor = int(parte_int, 2)
    for i, bit in enumerate(parte_frac, start=1):
        valor += int(bit) * (2 ** -i)
    return -valor if neg else valor


num1  = Decimal_Binario(10)
num2  = Decimal_Binario(2)









    
    
