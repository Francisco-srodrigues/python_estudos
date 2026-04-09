"""
Exercício 05- Número positivo, negativo ou zero
    Leia um número e informe:
    - Positivo
    - Negativo
    - Zero
"""
# Data: 09/04/2026
# Autor: Francisco Rodrigues

# Entrada de dados
numero = int(input('Digite um número: '))

# Estrutura Condicional
if numero > 0:
    print(f'Número {numero} é positivo!')
elif numero < 0:
    print(f'Número {numero} é negativo!')
else:
    print(f'Número {numero} é zero!')

print('Fim do programa')