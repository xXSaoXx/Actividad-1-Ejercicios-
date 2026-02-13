import math

class circulo:
    def calcular_area(radio):
        return math.pi * math.pow(radio, 2)
    def calcular_perimetro(radio):
        return 2* math.pi * radio

radio = 3.0

area = circulo.calcular_area(radio)
perimetro = circulo.calcular_perimetro(radio)

print(f"Area del cuadrado: {area}")
print(f"Perimetro del cuadrado: {perimetro}")