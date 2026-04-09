raio = float(input("Informe o raio do cone: "))
altura = float(input("Informe a altura do cone: "))
pi = 3.14
area_base = pi * (raio ** 2)
volume = (area_base * altura) / 3
print("O volume do cone é:", volume)