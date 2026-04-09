pi = 3.14
r = float(input("Informe o raio do cilindro: "))
h = float(input("Informe a altura do cilindro: "))
area_base = pi * (r ** 2)
area_lateral = 2 * pi * r * h
area_total = 2 * area_base + area_lateral
print("A área do cilindro é:", area_total)