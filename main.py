import os
import subprocess
import sys


def ejecutar_script(nombre_archivo):
    if os.path.exists(nombre_archivo):
        print(f"\n--- Ejecutando {nombre_archivo} ---\n")
        subprocess.run([sys.executable, nombre_archivo])
    else:
        print(f"\n[Error]: No se encontró el archivo {nombre_archivo}")


def menu():
    while True:
        print("\n==========================================")
        print("   SISTEMA INTEGRADO - GRUPO 52")
        print("==========================================")
        print("1. Consulta SMD630")
        print("2. Escenario 1 (Tarea 3)")
        print("3. Escenario 2 (Tarea 2)")
        print("4. Inicialización de variables")
        print("5. Salir")
        print("==========================================")

        opcion = input("Selecciona una opción (1-5): ")

        if opcion == "1":
            ejecutar_script("consulta_smd630.py")
        elif opcion == "2":
            ejecutar_script("escenario_1_tarea_3_reparado_final.py")
        elif opcion == "3":
            ejecutar_script("escenario_2_tarea_2.py")
        elif opcion == "4":
            ejecutar_script("inicialización_variables.py")
        elif opcion == "5":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    menu()
