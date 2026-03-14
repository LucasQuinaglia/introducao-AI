'''[EXERCÍCIOS] Variáveis e tipos
Defina as variáveis x = 1, y = 2.3 e z = x+y. Qual o tipo de x, y e z?'''

x = 1
y = 2.3
z = x + y

print(isinstance(x, int))
print(isinstance(y, float))
print(isinstance(z, float))

'''Defina as variáveis x = 1, y = 4 e z = x/y. Qual o valor de z?'''

x = 1
y = 4
z = x/y

print(z)

'''Defina as variáveis x = 1.0, y = 4 e z = x/y. Qual o valor de z?'''

x = 1.0
y = 4
z = x/y

print(z)

'''Calcule seu Índice de Massa Corporal (IMC).
IMC=pesoaltura2'''

w = 65.8
h = 1.76

imc = w/(h**2)

print(imc)