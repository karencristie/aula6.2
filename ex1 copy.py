#Faça um programa que peça uma nota, entre zero e dez. 
# Mostre uma mensagem caso o valor seja inválido e continue pedindo até que o usuário informe um valor válido.
'''
continua = True
while continua:
    nota = int(input('Digite uma nota entre[0 e 10]'))
    if nota <0 or nota>10:
        print("Digite um valor válido")
    else:
        print("Você digitou um valor válido")
        continua = False # ao invés de usar o break, foi usado um flag lógico
'''
try:
    while True:
       nota = int(input('Digite uma nota entre[0 e 10]'))
       if nota <0 or nota>10:
           print("Digite um valor válido")
       else:
           print("Você digitou um valor válido")
           break
except ValueError:
    print("digite um número inteiro")