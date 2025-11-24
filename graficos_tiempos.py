import time
import matplotlib.pyplot as plt
from codigo_original import calcular_primos
from codigo_optimizado import calcular_primos_optimizado

def medir_tiempos(funcion, repeticiones=5, limite_superior=100_000):
    tiempos = []
    for _ in range(repeticiones):
        inicio = time.time()
        funcion(limite_superior)
        fin = time.time()
        tiempos.append(fin - inicio)
    return tiempos

if __name__ == "__main__":
    repeticiones = 5
    limite = 100_000

    tiempos_original = medir_tiempos(calcular_primos, repeticiones, limite)
    tiempos_optimizado = medir_tiempos(calcular_primos_optimizado, repeticiones, limite)

    plt.figure()
    plt.hist(tiempos_original, alpha=0.5, label="Original")
    plt.hist(tiempos_optimizado, alpha=0.5, label="Optimizado")
    plt.legend()
    plt.title("Distribución de tiempos")
    plt.savefig("histograma_tiempos.png", dpi=300)

    plt.figure()
    plt.bar(["Original", "Optimizado"], 
            [sum(tiempos_original)/repeticiones, sum(tiempos_optimizado)/repeticiones])
    plt.title("Comparativa de tiempos")
    plt.savefig("comparativa_tiempos.png", dpi=300)

    print("Gráficos generados.")
