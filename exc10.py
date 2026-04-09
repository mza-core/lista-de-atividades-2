pi = 3.14
r = float(input("Informe o raio do cilindro: "))
h = float(input("Informe a altura do cilindro: "))
area_base = pi * (r ** 2)
volume = (area_base * h) / 3
print("O volume do cilindro é:", volume)