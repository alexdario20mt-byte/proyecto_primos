# Documentación del Proyecto

# Optimización de búsqueda de números primos en Python

## Introducción

El objetivo de este proyecto es analizar y optimizar un programa en Python que calcula todos los números primos en el rango de 1 a 100 000. En la primera parte se 
implementó un código original sin optimización en el archivo "codigo_original.py". Este programa utiliza un enfoque directo: para cada número del rango, se comprueba si 
es divisible por algún entero entre 2 y n-1. Si no se encuentra ningún divisor, el número se considera primo y se agrega a una lista.

Aunque este enfoque es correcto, presenta varios problemas de rendimiento. Realiza un número muy elevado de operaciones de división, muchas de ellas innecesarias.
Además, no aprovecha propiedades matemáticas simples, como que no es necesario probar divisores mayores que la raíz cuadrada del número. Tampoco se utilizan estructuras
de datos eficientes. Como resultado, el tiempo total de ejecución puede ser muy alto para rangos grandes.
Este análisis inicial sirve de punto de referencia para comparar los tiempos con la versión optimizada.

## Optimización

En la segunda parte se creó una nueva rama en Git llamada "optimizacion-codigo" y se implementó una versión mejorada del algoritmo en el archivo "codigo_optimizado.py".
Para esta versión se aplicaron varias optimizaciones:

### 1. Reducción del rango del bucle mediante raíz cuadrada  
En lugar de verificar todos los posibles divisores entre 2 y n-1, solo se comprueban divisores hasta "sqrt(n)". Esto reduce drásticamente el número de divisiones.

### 2. Descarte de casos triviales y números pares  
- Números menores que 2 no son primos.  
- El número 2 es el único primo par.  
- Todos los pares mayores a 2 se descartan inmediatamente.  
Esto elimina casi la mitad de las operaciones.

### 3. Uso de *list comprehensions*  
La lista de números primos se construye con una sintaxis más rápida y limpia:

```python
primos = [n for n in numeros if es_primo_optimizado(n)]


4. Uso de NumPy

El rango de valores se genera con numpy.arange, lo que mejora el manejo de la secuencia y deja el código preparado para futuras optimizaciones vectorizadas.

Resultados

Para evaluar las mejoras se usaron dos tipos de mediciones:

✔ Tiempos de ejecución

Se ejecutaron ambas versiones varias veces y se midieron sus tiempos. Los resultados se utilizaron para generar:

histograma_tiempos.png: muestra la distribución de tiempos del original y del optimizado.

comparativa_tiempos.png: compara los tiempos promedio mediante un gráfico de barras.

El tiempo del código optimizado es MUY inferior al del original.

✔ Profiling con cProfile

Se ejecutó profiling_primos.py, que generó los archivos:

profiling_original.txt

profiling_optimizado.txt

En el perfil del código original se ve que la mayor parte del tiempo se gasta dentro de la función es_primo, debido al número enorme de operaciones realizadas.

En el perfil del código optimizado, aunque es_primo_optimizado sigue siendo la función más pesada, su tiempo total disminuye considerablemente.

Conclusiones

Este proyecto permitió transformar un código lento y poco eficiente en una versión optimizada aplicando técnicas simples pero poderosas.
Entre los aprendizajes se destacan:

La importancia de reducir el rango de búsqueda con propiedades matemáticas.

El beneficio de usar sintaxis más eficiente como list comprehensions.

El valor de las herramientas de profiling para entender cuellos de botella.

Cómo NumPy puede integrarse incluso en soluciones no totalmente vectorizadas.

Como trabajo futuro podrían implementarse:

La criba de Eratóstenes para mejorar aún más el rendimiento.

Paralelización usando múltiples núcleos.

Visualización adicional o interfaz gráfica.

Este proyecto demuestra buenas prácticas de desarrollo: uso de control de versiones, optimización progresiva, análisis comparativo y documentación técnica clara.