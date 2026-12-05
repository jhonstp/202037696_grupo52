import os
import subprocess
import sys

# Constantes del sistema
SEPARADOR = "=" * 42


def ejecutar_script(nombre_archivo):
    """Ejecuta el archivo Python seleccionado si existe."""
    if os.path.exists(nombre_archivo):
        print(f"\n--- Ejecutando {nombre_archivo} ---\n")
        subprocess.run([sys.executable, nombre_archivo])
    else:
        print(f"\n[Error]: No se encontró el archivo {nombre_archivo}")


def menu():
    """Muestra el menú principal del sistema integrado."""
    while True:
        print("\n" + SEPARADOR)
        print("   SISTEMA INTEGRADO - GRUPO 52")
        print(SEPARADOR)
        print("1. Consulta SMD630")
        print("2. Escenario 1 (Tarea 3)")
        print("3. Escenario 2 (Tarea 2)")
        print("4. Escenario 3 (Tarea 2)")
        print("5. Escenario 3 (Tarea 3)")
        print("6. Inicialización de variables")
        print("7. Salir")
        print(SEPARADOR)

        opcion = input("Selecciona una opción (1-7): ")

        if opcion == "1":
            ejecutar_script("consulta_smd630.py")
        elif opcion == "2":
            ejecutar_script("escenario_1_tarea_3_reparado_final.py")
        elif opcion == "3":
            ejecutar_script("escenario_2_tarea_2.py")
        elif opcion == "4":
            ejecutar_script("escenario_3_tarea_2.py")
        elif opcion == "5":
            ejecutar_script("escenario_3_tarea_3.py")
        elif opcion == "6":
            ejecutar_script("inicialización_variables.py")
        elif opcion == "7":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    menu()
