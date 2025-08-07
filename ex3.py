"""Faça um programa que leia e valide as seguintes informações:

Nome: maior que 3 caracteres;
Idade: entre 0 e 150;
Salário: maior que zero;
Sexo: 'f' ou 'm';
Estado Civil: 's', 'c', 'v', 'd';
"""
#entrada do nome
nome = input('Digite seu nome')
while len(nome)<3:
    nome = input ('Digite o Nome')
#entrada da idade
idade = int(input('Digite sua idade [0 a 150]'))
#validação da idade
while idade <0 or idade>150:
        print("idade inválida! Redigite")
        idade = input ("digite a sua idade")

sexo = (input('Digite seu sexo f/m'))
sexo = sexo.lower()
while sexo!="f" and sexo!="m" :
        print("Sexo inválido! Redigite")
        sexo = input ("digite seu sexo")
        sexo = sexo.lower()
        
salario = float(input('Digite o valor do salário'))
while salario < 0:
        print("Salário inválido! Tente novamente")
        salario = float(input("Digite o valor do seu salário"))

estado_civil = input ('Digite seu estado civil')
estado_civil = estado_civil.lower
while estado_civil != 's' and estado_civil != 'c' and estado_civil != 'd' and estado_civil != 'v' :
       print('Estado Civil inválido, tente novamente')
       estado_civil = input("Digite o estado Civil")
       estado_civil = estado_civil.lower
       

 

"""

    Salario = (input('Digite seu salário'))
    sexo = (input('Digite seu sexo [f /m]'))
    civil = (input('Digite seu estado civil [s, c, v, d]'))
    if nome == senha:
        print("Digite um valor válido")
    else:
        print("Você digitou um valor válido")
        break #interrompe
    '''
"""

  
 

