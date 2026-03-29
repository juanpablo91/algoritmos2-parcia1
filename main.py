import time
import random

#generar un arreglo de tamaño n con numeros aleatorios entre 1 y 100
def generate_random_array(size):
    if size is None or size <= 0:#manejo de errores para el tamaño del arreglo
        raise ValueError("Size must be a positive integer.")
    return [random.randint(1, 100) for _ in range(size)]

#ordenar el arreglo utilizando el algoritmo de bubble sort
def bubble_sort(arr,metrics=None):
    if metrics is None:
        metrics = {}
    n = len(arr)
    for i in range (n): #recorrer todo el arreglo
        count_frequencies(metrics, "Pasadas")

        for j in range(0, n-i-1): #recorrer el arreglo desde el inicio hasta n-i-1, ya que los ultimos i elementos ya estan ordenados
            count_frequencies(metrics, "Comparaciones")

            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j] #swap
                count_frequencies(metrics, "Intercambios")
    return metrics

#buscar en el arreglo utilizando el algoritmo de busqueda binaria
def binary_search(arr, target, metrics=None):
    if metrics is None:
        metrics = {}
        
    begin = 0
    end = len(arr) - 1
    while begin <= end:
        count_frequencies(metrics, "Pasadas")
        mid = (begin + end) // 2
        count_frequencies(metrics, "Comparaciones")
        if arr[mid] == target:
            count_frequencies(metrics, "Elementos encontrados")
            return mid
            count_frequencies(metrics, "Comparaciones")
        elif arr[mid] < target:
            begin = mid + 1    
        else:
            end = mid - 1
    count_frequencies(metrics, "Elementos no encontrados")
    return None

def analyze_complexity():
    pass

def count_frequencies(metrics,key,value=1):
    metrics[key] = metrics.get(key, 0) + value


#metodo principal
def main():
    print("""
    ╔═══════════════════════════════════════════════════════ ╗
    ║                 Parcial 1 ALgoritmos-2                 ║
    ║                                                        ║
    ║   Ordenamiento y Búsqueda en Python                    ║
    ║   Con algoritmo binario y burbuja                      ║
    ╚════════════════════════════════════════════════════════╝
    """)
    #ingresar el tamaño del arreglo
    while True:
        try:
            size = int(input("Ingrese el tamaño del arreglo (n): "))
            if size <= 0:
                print("Por favor, ingrese un número entero positivo.")
                continue
            break
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número entero.")

    #generar el arreglo
    arr = generate_random_array(size)
    print("Arreglo generado:", arr)
    metrics_bs={} #metricas para el bubble sort

    #Algoritmo de ordenamiento y analitica
    print("Ordenando el arreglo...")
    start_time = time.time()
    bubble_sort(arr,metrics_bs)
    end_time = time.time()
    print("Arreglo ordenado:", arr)
    print(f"Tiempo de ordenamiento: {end_time - start_time:.6f} segundos")
    print("Métricas del Bubble Sort:")
    print(f"Pasadas: {metrics_bs.get('Pasadas', 0)}")
    print(f"Comparaciones: {metrics_bs.get('Comparaciones', 0)}") 
    print(f"Intercambios: {metrics_bs.get('Intercambios', 0)}")



    #Busqueda binaria y Analitica
    print("Ingrese el número a buscar en el arreglo:")
    metrics_bin={} #metricas para la busqueda binaria
    while True:
        try:
            target = int(input("Número a buscar: "))
            break
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número entero.")
    result = binary_search(arr, target, metrics_bin)
    print(f"Buscando el número {target} en el arreglo...")
    if result is not None:
        print(f"Elemento encontrado en el índice: {result}")
    else:
        print("Elemento no encontrado.")
    print("Métricas de la Búsqueda Binaria:")
    print(f"Pasadas: {metrics_bin.get('Pasadas', 0)}")
    print(f"Comparaciones: {metrics_bin.get('Comparaciones', 0)}")
    print(f"Elementos encontrados: {metrics_bin.get('Elementos encontrados', 0)}")
    print(f"Elementos no encontrados: {metrics_bin.get('Elementos no encontrados', 0)}")
    
    # Comparativa teórica




if __name__ == "__main__": main()
