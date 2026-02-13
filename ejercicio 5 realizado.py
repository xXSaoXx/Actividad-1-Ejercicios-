import math

suma = 0 
x = 20
y = 40

suma = suma + x
x = x + math.pow(y, 2)
suma = suma + (x/y)

print(f"El valor de la suma es: {suma}")
print(f"El valor de x es: {x}")
print(f"El valor de y es: {y}")