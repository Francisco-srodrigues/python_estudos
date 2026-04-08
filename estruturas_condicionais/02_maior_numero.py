"""
Questão 2- Maior de dois números
Solicite dois números e mostre qual é o maior (ou se são iguais)
"""

# Data: 08/04/2026
# Autor: Francisco Rodrigues

# Entrada de dados
numero1 = int(input('Digite o primeiro número: '))
numero2 = int(input('Digite o segundo número: '))

# Estrutura Condicional
if numero1 > numero2:
    print(f'O número {numero1} é o maior!')
elif numero2 > numero1:
    print(f'O número {numero2} é o maior!')
else:
    print(f'Os números {numero1} e {numero2} são iguais.')

print('Fim do programa')