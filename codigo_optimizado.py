import time
import math
import numpy as np

def es_primo_optimizado(n: int) -> bool:
    if n < 2: return False
    if n == 2: return True
    if n % 2 == 0: return False
    limite = int(math.isqrt(n))
    for i in range(3, limite + 1, 2):
        if n % i == 0:
            return False
    return True

def calcular_primos_optimizado(limite_superior: int = 100_000) -> list[int]:
    numeros = np.arange(2, limite_superior + 1, dtype=int)
    primos = [int(n) for n in numeros if es_primo_optimizado(int(n))]
    return primos

if __name__ == "__main__":
    inicio = time.time()
    primos = calcular_primos_optimizado()
    fin = time.time()
    print(f"Cantidad de primos encontrados (optimizado): {len(primos)}")
    print(f"Tiempo de ejecución optimizado: {fin - inicio:.4f} segundos")
