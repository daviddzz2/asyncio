import asyncio
import time

# Función asíncrona que simula una tarea lenta (como acceso a red)
async def tarea(nombre, segundos):
    print(f"[{nombre}] Empezando...")
    await asyncio.sleep(segundos)
    print(f"[{nombre}] Terminada tras {segundos} segundos.")

# Función principal donde lanzamos tareas concurrentemente
async def main():
    inicio = time.perf_counter()

    # Lanzamos tres tareas a la vez
    await asyncio.gather(
        tarea("A", 3),
        tarea("B", 2),
        tarea("C", 1)
    )

    fin = time.perf_counter()
    print(f"Todas las tareas han terminado en {fin - inicio:.2f} segundos.")

if __name__ == "__main__":
    asyncio.run(main())
