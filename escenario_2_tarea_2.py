# ESCENARIO 2 
# Dosificación de Presión en Red de Gas Natural 
# Transductor XMLP010BC71F

# Constantes del sistema
MAX_LECTURAS = 10
PRESION_CRITICA = 6.0
PRESION_MINIMA = 2.0
PRESION_MAXIMA = 4.5
INCREMENTO_INYECCION = 0.5
INCREMENTO_NOMINAL = 0.1
DECREMENTO_PURGA = 0.8

# Inicialización de variables
presion = 0

for lectura in range(MAX_LECTURAS): 
    if presion >= PRESION_CRITICA: 
        print("CRÍTICO: Ruptura inminente. Abortar.") 
        break 
     
    if presion < PRESION_MINIMA: 
        print("Acción: Inyectando presión a la red")
        presion += INCREMENTO_INYECCION 
    elif PRESION_MINIMA <= presion <= PRESION_MAXIMA: 
        print("Acción: Flujo nominal estabilizado") 
        presion += INCREMENTO_NOMINAL 
    else: 
        print("Acción: Purga de emergencia abierta") 
        presion -= DECREMENTO_PURGA
