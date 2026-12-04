
# ESCENARIO 1
mapa_bme680 = {
    # Configuracion de filtro
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    # Control de gas
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    # Datos de humedad
    "0x62": {"status": True, "calib_val": 88, "limit": 90}
}

# Nombres asociados a las direcciones de memoria
nombres_registros = {
    "configuracion de filtro": "0x60",
    "control de gas": "0x61",
    "datos de humedad": "0x62"
}

MAX_CONSULTAS = 5
consultas = 1

while consultas <= MAX_CONSULTAS:
    print("\n" + "=" * 116)
    print(f"[Consulta {consultas}/{MAX_CONSULTAS}]")

    usuario = input(
        "Ingrese la dirección hexadecimal, el nombre "
        "del registro o escriba 'salir' para finalizar consulta: "
    ).strip().lower()

    if usuario == "salir":
        break

    # Buscar primero por dirección y después por nombre
    direccion = (
        usuario if usuario in mapa_bme680 
        else nombres_registros.get(usuario)
    )
    
    # Recuperar el registro mediante el método seguro .get()
    registro = mapa_bme680.get(direccion)

    if registro is not None:
        print("\nDatos del registro consultado:")
        print(f"Dirección: {direccion}")
        print(f"Estado: {registro.get('status', 'No disponible')}")
        print(
            f"Valor de calibración: "
            f"{registro.get('calib_val', 'No disponible')}"
        )
        print(f"Límite: {registro.get('limit', 'No disponible')}")

        consultas += 1
    else:
        print(
            "\nConsulta incorrecta: registro no encontrado, "
            "por favor vuelva a intentarlo"
        )
    
print(
    "\nHas superado el número máximo de consultas permitidas " 
    "o has finalizado la consulta"
)
