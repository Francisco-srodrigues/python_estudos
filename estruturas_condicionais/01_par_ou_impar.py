"""
Questão 1- Par ou Ímpar
Peça um número ao usuário e informe se ele é par ou ímpar.
"""
# Data: 08/04/2026
# Autor: Francisco Rodrigues

# Entrada de dados
numero = int(input('Digite um número: '))

# Estrutura condicional
if numero % 2 == 0:
    print(f'O número {numero} é par!')
else:
    print(f'O número {numero} é ímpar!')

print('Fim do programa!')