import asyncio
import time

# Función asíncrona normal
async def tarea(nombre, segundos):
    print(f"[{nombre}] Empezando...")
    await asyncio.sleep(segundos)
    print(f"[{nombre}] Terminada tras {segundos} segundos.")

# Tarea que lanza una excepción
async def tarea_con_error(nombre, segundos):
    print(f"[{nombre}] Empezando...")
    await asyncio.sleep(segundos)
    raise Exception(f"[{nombre}] ¡Error simulado después de {segundos} segundos!")

# Función principal con manejo de errores
async def main():
    inicio = time.perf_counter()

    try:
        await asyncio.gather(
            tarea("A", 3),
            tarea("B", 2),
            tarea("C", 1),
            tarea_con_error("D", 1.5)  # Esta dará error
        )
    except Exception as e:
        print(f"Se capturó un error: {e}")

    fin = time.perf_counter()
    print(f"Ejecución finalizada en {fin - inicio:.2f} segundos (con error).")

if __name__ == "__main__":
    asyncio.run(main())
