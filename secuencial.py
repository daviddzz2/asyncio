import time

# Función síncrona que simula una tarea lenta
def tarea_secuencial(nombre, segundos):
    print(f"[{nombre}] Empezando...")
    time.sleep(segundos)
    print(f"[{nombre}] Terminada tras {segundos} segundos.")

# Versión secuencial
def main_secuencial():
    inicio = time.perf_counter()

    tarea_secuencial("A", 3)
    tarea_secuencial("B", 2)
    tarea_secuencial("C", 1)

    fin = time.perf_counter()
    print(f"Todas las tareas han terminado en {fin - inicio:.2f} segundos.")

if __name__ == "__main__":
    main_secuencial()
