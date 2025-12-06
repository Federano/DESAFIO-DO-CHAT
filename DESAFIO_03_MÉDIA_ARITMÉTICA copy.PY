# DESAFIO_03_BASEADO_NO_DESAFIO_02°_DO_CHAT

""" 
MÉDIA ARITMÉTICA (Cuidado com a Pegadinha!)
Desenvolva um programa que leia as duas notas de um aluno em uma matéria. No final, o programa deve mostrar a média entre elas.

Requisitos:

O usuário deve digitar a Nota 1 (pode ser quebrada, ex: 5.5).

O usuário deve digitar a Nota 2.

O sistema calcula e mostra a média.

Personalização: Pergunte também o nome do aluno no começo para usar no print final (ex: "A média do aluno João é...") 

"""

import time

print("O objetivo desse programa é ler duas notas do aluno em uma matéria e mostrar a média final do aluno.")
time.sleep(3)
print("Vamos ver se está tudo certo com o meu código...")
time.sleep(3)

nome_do_aluno = input("Por favor, digite o seu nome: ")
time.sleep(2)
nome_da_materia = input("Digite o nome da matéria: ")
time.sleep(3)

nota_01 = int(input(f"{nome_do_aluno}, por favor, digite a sua 1° nota: "))
nota_02 = int(input(f"{nome_do_aluno}, por favor, digite a sua 2° nota: "))

calculo_das_notas = ((nota_01 + nota_02) / 2)
time.sleep(3)

print(f"A média do aluno {nome_do_aluno} na matéria {nome_da_materia} é: {calculo_das_notas}")