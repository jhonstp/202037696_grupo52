# ESCENARIO 3: Medidor de Flujo Ultrasónico TUF-2000M-TM-1 (Tarea 3)

modbus_tuf = {
    "0x01": {
        "name": "Caudal Instantáneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "name": "Velocidad del Fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "name": "Totalizador Positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}

MAX_INTENTOS = 3
intentos = 0

while intentos < MAX_INTENTOS:
    consulta = input("Ingrese el registro a buscar (ej. 0x01 o 'salir'): ")
    
    if consulta.lower() == "salir":
        break
        
    resultado = modbus_tuf.get(consulta)
    
    if resultado:
        print("Resultado:", resultado)
        intentos = 0
    else:
        intentos += 1
        print(
            f"Registro no encontrado. " 
            f"Intento {intentos} de {MAX_INTENTOS}"
        )

print("Programa finalizado.")
