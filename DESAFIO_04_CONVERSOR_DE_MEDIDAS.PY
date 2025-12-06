# DESAFIO_04_BASEADO_NO_DESAFIO_03°_DO_CHAT

""" 
CONVERSOR DE MEDIDAS
Sua missão: Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.

Cenário Real: Imagine que você é um pedreiro ou arquiteto e precisa converter a medida de uma parede rapidamente.

Requisitos:

O programa deve pedir a medida em metros (ex: o usuário pode digitar 2.5 metros).

O programa deve calcular quantos centímetros isso vale.

O programa deve calcular quantos milímetros isso vale.

Mostre os resultados na tela de forma organizada. 

"""
import time

print("O objetivo desse programa é ler um valor em metros e exibir o valor convertido em centímetros e milímetros.")
time.sleep(3)

print("Você é um arquiteto que precisa converter a medida de uma parede rapidamente para o pedreiro")
time.sleep(3)

medida_em_metros = float(input("Por favor, digite quantos metros a parede tem: "))
metro_em_centimetros = (medida_em_metros * 100)
metro_em_milimetros = (medida_em_metros * 1000)


print(f"O valor {medida_em_metros}, convertido em centímetros ficar no valor de {metro_em_centimetros} e em milímetros ficar no valor de {metro_em_milimetros}.")
time.sleep(3)

print("Você acabou de criar um conversor de medidas funcional.")

