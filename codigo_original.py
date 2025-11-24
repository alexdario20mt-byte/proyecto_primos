import time

def es_primo(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def calcular_primos(limite_superior: int = 100_000) -> list[int]:
    primos = []
    for n in range(2, limite_superior + 1):
        if es_primo(n):
            primos.append(n)
    return primos

if __name__ == "__main__":
    inicio = time.time()
    primos = calcular_primos()
    fin = time.time()
    print(f"Cantidad de primos encontrados: {len(primos)}")
    print(f"Tiempo de ejecución: {fin - inicio:.4f} segundos")
