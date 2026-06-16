peso = float(input('digite o peso da pessoa: '))

altura = float(input('digite a altura da pessoa: '))

calculo = (peso / (altura * altura))

if (calculo < 18.5):
    print("Abaixo da media")
elif (calculo < 24.9):
    print("Peso normal")
elif (calculo < 29.9):
    print("Sobrepeso")
elif (calculo < 34.9):
    print("Obesidade Grau I")
elif (calculo < 39.9):
    print("Obesidade Grau II")
else:
    print("Obesidade Grau III (grave)")


print( f"A classificação da pessoa e {calculo:.2f}")