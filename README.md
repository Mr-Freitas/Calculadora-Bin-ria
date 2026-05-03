# 🧮 Calculadora Binária (Manual Logic)

Este projeto é uma calculadora que converte entradas decimais para binário e realiza as quatro operações matemáticas fundamentais (+, -, *, /) diretamente em binário.

O grande diferencial deste projeto é que **não foram utilizadas bibliotecas externas** para as operações ou conversões. Toda a lógica de manipulação de bits, alinhamento de strings e aritmética binária foi implementada manualmente.

## 🚀 Funcionalidades

- **Conversão Decimal-Binário:** Algoritmo próprio para transformar inteiros em strings binárias.
- **Operações Aritméticas Manuais:**
  - **Soma:** Implementação de lógica *Full Adder* (bit a bit com carry).
  - **Subtração:** Utilização de conceitos de complemento de dois ou manipulação de sinal.
  - **Multiplicação:** Algoritmo de deslocamento e soma.
  - **Divisão:** Lógica de divisões sucessivas ou subtrações binárias.
- **Formatação de Saída:** Exibição clara dos bits alinhados para facilitar a leitura.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x:** Linguagem base para a implementação da lógica.
- **Sem Dependências:** Apenas built-ins do Python (foco em algoritmos puros).

## 📖 Como funciona?

Diferente de usar apenas um `bin(a + b)`, este projeto desce ao nível da lógica booleana:
1. Recebe dois números decimais.
2. Converte-os para binário usando divisões sucessivas por 2.
3. Realiza a operação escolhida bit a bit, gerenciando manualmente o *carry* (vai-um) ou *borrow* (empréstimo).
4. Retorna o resultado em binário e sua representação decimal correspondente.

<img width="1100" height="537" alt="image" src="https://github.com/user-attachments/assets/8e586de7-9be9-45ec-af7a-a3099bff4c6c" />
