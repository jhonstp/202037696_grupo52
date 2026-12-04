# Frederick Carrasco
# Curso 202037696_52

# Inicialización de variables
temperatura = 25.0
sistema_activo = True
enfriando = False
ciclos = 0

# Constantes del sistema
MAX_CICLOS = 100
TEMP_EMERGENCIA = 130
TEMP_MINIMA = 115
TEMP_MAXIMA = 121

# Limitar el número de ciclos para evitar un bucle infinito
while sistema_activo and ciclos < MAX_CICLOS:
    ciclos += 1    
    
    # Simulación de falla térmica externa para probar la parada de emergencia
    if ciclos == MAX_CICLOS:
        temperatura = 132
        
    # Control de temperatura
    if temperatura > TEMP_EMERGENCIA:
        print(f"[{temperatura:.1f}°C] ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False
    elif enfriando:
        temperatura -= 3
        print(f"[{temperatura:.1f}°C] Enfriando autoclave...")
        if temperatura <= TEMP_MINIMA:
            enfriando = False
    elif temperatura < TEMP_MINIMA:
        print(f"[{temperatura:.1f}°C] Estado: Calentando autoclave")
        temperatura += 2
    elif TEMP_MINIMA <= temperatura <= TEMP_MAXIMA:
        print(f"[{temperatura:.1f}°C] Estado: Fase estable de esterilización")
        temperatura += 1
    else:  # temperatura > TEMP_MAXIMA y no está en modo enfriando
        print(f"[{temperatura:.1f}°C] Estado: Enfriamiento activo")
        enfriando = True 
