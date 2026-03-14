'''[EXERCÍCIOS] Operadores e Comparações
Defina a variável x = 7:
x * 2 é maior que 10?
x / 3 é menor que 5?
x ao quadrado é igual a 49?'''

import math

x = 7

print(x*2 > 10)
print(x/3 < 5)
print(x**2 == 49)

'''Defina a variável y = 3:
y é menor que 10 e x é maior que 10?
y é maior ou igual a 3 ou x é igual a 8?
y não é igual a 4?'''

y = 3
x = 7

print(y < 10 and x > 10)
print(y >= 3 or x == 8)
print(y != 4)

'''Calcule seu Índice de Massa Corporal (IMC).
IMC=pesoaltura2
'''

w = 65.8
h = 1.76

imc = w/(h**2)

print(imc)