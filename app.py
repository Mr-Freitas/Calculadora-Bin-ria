import os
import time
from Ferramentas import *
from Dividir import dividir
from Multiplicar import multiplicar
from Somar import somar
from Subtrair import subtrair


def mostrar_abertura():
  
    CIANO = "\033[36m"
    VERDE = "\033[32m"
    RESET = "\033[0m"
    NEGRITO = "\033[1m"

    os.system('cls' if os.name == 'nt' else 'clear')

    
    print(f"{CIANO}{NEGRITO}" + "="*120)
    print(f"\t{'INSTITUTO FEDERAL BAIANO':^90}") 
    print(f"\t{'CAMPUS SENHOR DO BONFIM':^90}")
    print("="*120 + RESET)
    
    print(f"\n{VERDE}ALUNO:{RESET} Roberto de Souza Freitas")
    print(f"{VERDE}DISCIPLINA:{RESET} Matemática Aplicada")
    print(f"{VERDE}PROFESSOR:{RESET} Sandro Ferreira de Lima") 
  

    print(f"\n{CIANO}" + "="*120 + RESET)
    print(f"{'Iniciando Calculadora Binária...':^120}")
    
    
    time.sleep(2)
def mostrar_menu():
    # Definição de cores
    AZUL = "\033[34m"
    AMARELO = "\033[33m"
    CIANO = "\033[36m"
    NEGRITO = "\033[1m"
    RESET = "\033[0m"

    print(f"\n{AZUL}{NEGRITO}╔" + "═" * 38 + "╗")
    print(f"║{CIANO}       OPERAÇÕES DISPONÍVEIS        {AZUL}║")
    print(f"╠" + "═" * 38 + "╣")
    print(f"║ {AMARELO}1. {RESET}Soma Binária                  {AZUL}║")
    print(f"║ {AMARELO}2. {RESET}Subtração Binária             {AZUL}║")
    print(f"║ {AMARELO}3. {RESET}Multiplicação Binária         {AZUL}║")
    print(f"║ {AMARELO}4. {RESET}Divisão Binária               {AZUL}║")
    print(f"║ {AMARELO}0. {RESET}Sair do Programa              {AZUL}║")
    print(f"╚" + "═" * 38 + "╝" + RESET)
def mostrar_operacao(nome_op, v1):
    AZUL = "\033[34m"
    RESET = "\033[0m"
    NEGRITO = "\033[1m"
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"\n{AZUL}{NEGRITO}" + "─" * 40)
    print(f"{nome_op:^40}")
    print("─" * 40 + RESET)
    print(f"  Saida: {v1}")
    print(f"{AZUL}" + "─" * 40 + RESET)


if __name__ == "__main__":
    mostrar_abertura()
    
    while(True):
        mostrar_menu()
        print()
        opcao = int(input("Digite o número da operação:"))
        
        if opcao == 0: 
            print(f"\n" + "="*120)
            print(f"{'Desligando...':^120}")
            break
        
        num1 = Decimal_Binario(float(input("Digite um número decimal:")))
        num2 = Decimal_Binario(float(input("Digite outro número decimal:")))
        
        match opcao:
            case 1:
                mostrar_operacao("Soma",somar(num1,num2))
            case 2:
                mostrar_operacao("Subtração",subtrair(num1,num2))
            case 3:
                mostrar_operacao("Multiplicação",multiplicar(num1,num2))
            case 4:
                mostrar_operacao("Divisão",dividir(num1,num2))
                
                
                
        