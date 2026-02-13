import math

class exponenciales:
    def calcular_cuadrado(num):
        return math.pow(num, 2)
    def calcular_cubo(num):
        return math.pow(num, 3)

num = 4.0

cuadrado = exponenciales.calcular_cuadrado(num)
cubo = exponenciales.calcular_cubo(num)

print(f"Cuadrado del numero: {cuadrado}")
print(f"Cubo del numero: {cubo}")