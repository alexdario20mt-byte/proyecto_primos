import cProfile
import pstats
from codigo_original import calcular_primos
from codigo_optimizado import calcular_primos_optimizado

def ejecutar_original():
    calcular_primos()

def ejecutar_optimizado():
    calcular_primos_optimizado()

if __name__ == "__main__":
    profiler_original = cProfile.Profile()
    profiler_original.runcall(ejecutar_original)
    with open("profiling_original.txt", "w") as f:
        stats = pstats.Stats(profiler_original, stream=f)
        stats.sort_stats("cumtime")
        stats.print_stats()

    profiler_opt = cProfile.Profile()
    profiler_opt.runcall(ejecutar_optimizado)
    with open("profiling_optimizado.txt", "w") as f:
        stats = pstats.Stats(profiler_opt, stream=f)
        stats.sort_stats("cumtime")
        stats.print_stats()

    print("Archivos generados.")
