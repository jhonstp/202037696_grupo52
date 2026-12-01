
# ANALIZADOR EASTRON SDM630
# Frederick Jesse Carrasco Grajales
# CC 1127621793

# Diccionario anidado corregido
power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

# Nombres de los registros
nombres = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia": "0x46"
}

# Control numerico de busquedas
max_intentos = 3
intentos = 0

while intentos < max_intentos:

    consulta = input(
        "\nIngrese direccion hexadecimal "
        "o nombre del registro: "
    ).strip().lower()

    # Buscar por nombre o direccion
    direccion = nombres.get(consulta, consulta)

    # Consulta segura del diccionario
    registro = power_sdm.get(direccion)

    if registro is not None:
        print("\n--- REGISTRO ENCONTRADO ---")
        print("Direccion:", direccion)
        print("Identificador:",
              registro.get("phase"))
        print("Formato de datos:",
              registro.get("data_format"))
        print("Limite de alarma:",
              registro.get("alarm_threshold"))
        break

    else:
        intentos += 1
        print("\nRegistro no encontrado.")
        print("Intentos restantes:",
              max_intentos - intentos)

if intentos == max_intentos:
    print("\nLimite de intentos alcanzado.")
    print("Consulta finalizada.")
