print("--------------------------------------------------------------------------------")
print("------------------------- Incertidumbre y Probabilidad -------------------------")
print("--------------------------------------------------------------------------------")

import random
# Simular 10 tiradas de un dado
tiradas = [random.randint(1, 6) for _ in range(10)]
print("Tiradas:", tiradas)
# Calcular probabilidad de obtener un número mayor a 4
exitos = sum(1 for t in tiradas if t > 4)
probabilidad = exitos / len(tiradas)
print(f"Veces que salió >4: {exitos}")
print(f"Probabilidad estimada: {probabilidad:.2f}")


print("----------------------------------------------------------------------------")
print("------------------------- Funciones de Pertenencia -------------------------")
print("----------------------------------------------------------------------------")

def triangular(x, a, b, c):
    """ 
    Función de pertenencia triangular.
    a: inicio de la base
    b: punto máximo (grado 1)
    c: fin de la base
    """
    if x <= a or x >= c:
        return 0
    elif a < x < b:
        return (x - a) / (b - a)
    elif b <= x < c:
        return (c - x) / (c - b)
    else:
        return 0

# Ejemplo: temperatura cálida en [15, 25, 35]
temperatura = 25
grado = triangular(temperatura, 15, 25, 35)
print(f"Grado de pertenencia de {temperatura}°C a 'cálida': {grado:.2f}")

# Pruebas adicionales
print(f"\nPruebas con diferentes temperaturas:")
print(f"10°C: {triangular(10, 15, 25, 35):.2f}")
print(f"20°C: {triangular(20, 15, 25, 35):.2f}")
print(f"25°C: {triangular(25, 15, 25, 35):.2f}")
print(f"30°C: {triangular(30, 15, 25, 35):.2f}")
print(f"40°C: {triangular(40, 15, 25, 35):.2f}")

print("-------------------------------------------------------------------------------------------")
print("------------------------- Defuzificación por Método del Centroide -------------------------")
print("-------------------------------------------------------------------------------------------")

# Valores y sus grados de pertenencia
valores = [10, 20, 30]
grados = [0.2, 0.5, 0.8]

# Fórmula del centroide: (Σ µ(x) * x) / (Σ µ(x))
numerador = sum(mu * x for mu, x in zip(grados, valores))
denominador = sum(grados)
centroide = numerador / denominador

print("Valores:", valores)
print("Grados de pertenencia:", grados)
print(f"Valor defuzificado (centroide): {centroide:.2f}")

# Cálculo detallado
print("\nCálculo detallado:")
print(f"Numerador: {grados[0]}×{valores[0]} + {grados[1]}×{valores[1]} + {grados[2]}×{valores[2]}")
print(f"         = {grados[0]*valores[0]} + {grados[1]*valores[1]} + {grados[2]*valores[2]}")
print(f"         = {numerador}")
print(f"Denominador: {grados[0]} + {grados[1]} + {grados[2]} = {denominador}")
print(f"Centroide: {numerador} / {denominador} = {centroide:.2f}")