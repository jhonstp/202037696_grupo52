# ESCENARIO 3: Sistema de Bombeo Hidroeléctrico (Tarea 2)
import time

# Constantes del sistema
NIVEL_FALLA_MINIMO = 0
NIVEL_FALLA_MAXIMO = 100
NIVEL_MINIMO = 15
NIVEL_MAXIMO = 85
INCREMENTO_BOMBA = 5
INCREMENTO_NORMAL = 2
DECREMENTO_NIVEL = 4
INTERVALO_MONITOREO = 1

# Inicialización de variables
nivel = 14
monitoreo = True

while monitoreo:
    if nivel == NIVEL_FALLA_MINIMO or nivel == NIVEL_FALLA_MAXIMO:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False
    elif nivel < NIVEL_MINIMO:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += INCREMENTO_BOMBA
    elif NIVEL_MINIMO <= nivel <= NIVEL_MAXIMO:
        print("Control: Operación hidráulica normal")
        nivel += INCREMENTO_NORMAL
    else:
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= DECREMENTO_NIVEL
        
    time.sleep(INTERVALO_MONITOREO)
