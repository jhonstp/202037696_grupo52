#Frederick Carrasco
#Curso 202037696_52

# Inicialización de variables
temperatura = 25.0
sistema_activo = True
enfriando = False
ciclos = 0
while sistema_activo and ciclos < 100: # Limitar el número de ciclos para evitar un bucle infinito
    ciclos += 1    
    # Simulación de falla térmica externa para probar la parada de emergencia
    if ciclos == 100:
        temperatura = 132
    # Control de temperatura
    if temperatura > 130:
        print(f"[{temperatura:.1f}°C] ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False
    elif enfriando:
        temperatura -= 3
        print(f"[{temperatura:.1f}°C] Enfriando autoclave...")
        if temperatura <= 115:
            enfriando = False
    elif temperatura < 115:
        print(f"[{temperatura:.1f}°C] Estado: Calentando autoclave")
        temperatura += 2
    elif 115 <= temperatura <= 121:
        print(f"[{temperatura:.1f}°C] Estado: Fase estable de esterilización")
        temperatura += 1
    else:  # temperatura > 121 y no está en modo enfriando
        print(f"[{temperatura:.1f}°C] Estado:enfriamiento activo")
        enfriando = True 
