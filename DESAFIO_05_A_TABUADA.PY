# DESAFIO_05_BASEADO_NO_DESAFIO_04°_DO_CHAT

""" 
A TABUADA (Versão Manual)
Sua missão: Faça um programa que leia um número inteiro qualquer e mostre na tela a sua tabuada (do 1 até o 10).

Requisitos:

Peça um número para o usuário (ex: o usuário digita 7).

O programa deve mostrar na tela o resultado de 7x1, 7x2, 7x3... até 7x10.

IMPORTANTE: Como você ainda não aprendeu "Laços de Repetição" (Loops), você terá que escrever 10 linhas de print, uma para cada conta.

Exemplo de como deve ficar a Saída na tela (se o usuário digitar 5):

------------
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
...
5 x 10 = 50
------------ 
"""
import time

print("O objetivo desse programa é ler um número inteiro qualquer e mostre na tela a sua tabuada completa do 1 até o 10.")
time.sleep(1)
print("Digite o numero que eu vou te mostrar a tabuada de 1 até 10 dele.")
time.sleep(1)

numero_digitado =int(input("Por favor, digite o numero: "))
Numero_01 = (numero_digitado * 1 )
Numero_02 = (numero_digitado * 2 )
Numero_03 = (numero_digitado * 3 )
Numero_04 = (numero_digitado * 4 )
Numero_05 = (numero_digitado * 5 )
Numero_06 = (numero_digitado * 6 )
Numero_07 = (numero_digitado * 7 )
Numero_08 = (numero_digitado * 8 )
Numero_09 = (numero_digitado * 9 )
Numero_10 = (numero_digitado * 10)

print(f"Aqui está a tabuada do numero {numero_digitado}")
time.sleep(3)

print(f"{numero_digitado} X 01 = {Numero_01}")
print(f"{numero_digitado} X 02 = {Numero_02}")
print(f"{numero_digitado} X 03 = {Numero_03}")
print(f"{numero_digitado} X 04 = {Numero_04}")
print(f"{numero_digitado} X 05 = {Numero_05}")
print(f"{numero_digitado} X 06 = {Numero_06}")
print(f"{numero_digitado} X 07 = {Numero_07}")
print(f"{numero_digitado} X 08 = {Numero_08}")
print(f"{numero_digitado} X 09 = {Numero_09}")
print(f"{numero_digitado} X 10 = {Numero_10}")


