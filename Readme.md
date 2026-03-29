# Análisis de Algoritmos: Bubble Sort y Búsqueda Binaria

## 1. Introducción

En este documento se analiza el comportamiento de dos algoritmos:
- Ordenamiento por burbuja (Bubble Sort)
- Búsqueda binaria (Binary Search)

Se realiza:
- Se genera un arreglo 
- Conteo de frecuencia de operaciones
- Análisis de orden de magnitud (Big-O)

---

## 2. Contador de Frecuencia

Para medir el número de operaciones, se utiliza un diccionario que permite contar dinámicamente eventos como comparaciones e intercambios, elementos encontrados y no encontrados

### Complejidad para el Burble sort

El algoritmo de ordenamiento representa una magnetiud de complejidad de O(n)*2, para casi todas las 
situaciones, exeptuando cuando el vector ya esta ordenado en el cual ya se aplica O(n), recalcar que hay mejores opciones de algoritmos, como el quick sort, merge sort con una complejidad 𝑂(𝑛 log𝑛) 


### Complejidad para el Burble sort

El algoritmo de búsqueda binaria tiene un orden de magnitud logarítmico 
𝑂(log𝑛) debido a que en cada iteración reduce el espacio de búsqueda a la mitad. Esto se refleja en el bajo crecimiento del contador de iteraciones.

