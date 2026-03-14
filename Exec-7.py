'''[EXERCÍCIOS] Controle de fluxo
Escreva um controle de fluxo condicional usando if, elif e else que indica se o seu Índice de Massa Corporal (IMC) está dentro do padrão recomendado pela OMS. O condicional deve usar os itens na coluna Teste para as condições e os itens na coluna Classificação em uma função print dentro da condicional:
Teste

Classificação

< 16

Magreza grave

16 a < 17

Magreza moderada

17 a < 18,5

Magreza leve

18,5 a < 25

Saudável

25 a < 30

Sobrepeso

30 a < 35

Obesidade Grau I

35 a < 40

Obesidade Grau II (severa)

> 40

Obesidade Grau III (mórbida)

'''
h = 3.5
w = 300.4
imc = w / (h**2)

if imc < 16:
    print("Magreza grave")

elif imc >= 16 and imc < 17:
    print("Magreza moderada")

elif imc >= 17 and imc < 18.5:
    print("Magreza leve")

elif imc >= 18.5 and imc < 25:
    print("Saudável")

elif imc >= 25 and imc < 30:
    print("Sobrepeso")

elif imc >= 30 and imc < 35:
    print("Obesidade Grau I")

elif imc >= 35 and imc < 40:
    print("Obesidade Grau II (severa)")

else:
    print("Obesidade Grau III (mórbida)")