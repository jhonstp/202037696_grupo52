
# ESCENARIO 1
mapa_bme680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},#Configuracion de filtro
    "0x61": {"status": True, "calib_val": 55, "limit": 200},#Control de gas
    "0x62": {"status": True, "calib_val": 88, "limit": 90}#Datos de humedad
}

# Nombres asociados a las direcciones de memoria
nombres_registros = {
    "configuracion de filtro": "0x60",
    "control de gas": "0x61",
    "datos de humedad": "0x62"
}

consultas = 1

while consultas <= 5:
    print("\n====================================================================================================================")
    print(f"[Consulta {consultas}/5]")

    usuario = input(
        "Ingrese la dirección hexadecimal, el nombre "
        "del registro o escriba 'salir' para finalizar consulta: "
    ).strip().lower()

    if usuario == "salir":
        break

    # Buscar primero por dirección y después por nombre
    direccion = usuario if usuario in mapa_bme680 else nombres_registros.get(usuario)

    # Recuperar el registro mediante el método seguro .get()
    registro = mapa_bme680.get(direccion)

    if registro is not None:
        print("\nDatos del registro consultado:")
        print(f"Dirección: {direccion}")
        print(f"Estado: {registro.get('status', 'No disponible')}")
        print(f"Valor de calibración: {registro.get('calib_val', 'No disponible')}")
        print(f"Límite: {registro.get('limit', 'No disponible')}")

        consultas += 1
    else:
        print("\nConsulta incorrecta: registro no encontrado, por favor vuelva a intentarlo")

    

print("\nHas superado el número máximo de consultas permitidas o has finalizado la consulta")
