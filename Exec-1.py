"""[EXERCÍCIOS] Módulos
Após importar o módulo math calcule:
x = cos(pi/2) + sin(pi/2)
x = √3
x = log2 10

[ ]
"""

import calendar
import math


x = math.cos(math.pi/2) + math.sin(math.pi/2)

print(x)

x = math.sqrt(3)

print(x)

x = math.log2(10)

print(x)

'''Importe o módulo calendar e descubra:
2018 é um ano bissexto (leap year)?
Dia 22 de Maio de 1992 foi que dia da semana?
O mês de Julho de 2000 começou em que dia da semana?'''

print(calendar.isleap(2018))

dia = list(calendar.day_abbr)
print(dia[calendar.weekday(1992, 5, 22)])

print(dia[calendar.weekday(2000, 6, 1)])