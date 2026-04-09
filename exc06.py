import math
def hipotenusa(a, b):
    return math.sqrt(a**2 + b**2)
a = float(input("Digite o primeiro lado: "))
b = float(input("Digite o segundo lado: "))
print("Hipotenusa =", hipotenusa(a, b))
