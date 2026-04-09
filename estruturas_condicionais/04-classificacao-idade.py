"""
Exercício 04- Classificação de idade
    Peça a idade e classifique:
    - Menor que 12 --> Criança
    - Entre 12 e 17 --> Adolescente
    - 18 ou mais --> Adulto
"""
# Data: 09/04/2026
# Autor: Francisco Rodrigues

# Entrada de dados
idade = int(input('Digite sua idade: '))

# Estrutura Condicional
if idade <12:
    print('Você é criança!')
elif idade < 18:
    print('Você é adolescente!')
else:
    print('Você é adulto!')
# Obs: Futuramente fazer melhorias a respeito do tratamento de entradas válidas.

print('Fim do programa')