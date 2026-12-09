# Esta librería sirve para mostrar mensajes de error
# y evitar repetir las mismas instrucciones en otros archivos.


# Avisa cuando un dato no se encuentra.
# Dato: qué se busca (por ejemplo, "Paquete"). Clave: su ID/folio/código.
def dato_no_encontrado(Dato, Clave):
    print(f"Error: {Dato} '{Clave}' no encontrado.")


# Avisa cuando un dato ya existe.
def dato_duplicado(Dato, Clave):
    print(f"Error: {Dato} '{Clave}' ya existe.")


# Muestra un mensaje cuando un dato es incorrecto.
def dato_invalido(mensaje):
    print(f"Error: {mensaje}")


# Solicita un número entero (repite hasta que sea válido).
def solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: Debes introducir un número entero.")


# Solicita un número decimal mayor que cero (repite hasta que sea válido).
# Rechaza texto, cero, negativos y también "nan" / "inf", que float() acepta.
def solicitar_decimal(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
        except ValueError:
            print("Error: Debes introducir un número válido.")
            continue

        # nan no es igual a sí mismo; inf no es una distancia real
        if valor != valor or valor == float("inf") or valor == float("-inf"):
            print("Error: Debes introducir un número válido.")
            continue

        if valor <= 0:
            print("Error: El valor debe ser mayor que cero.")
            continue

        return valor


# Solicita una opción dentro de un rango permitido.
# (Los parámetros ya no se llaman min/max para no tapar las funciones de Python.)
def solicitar_opcion(mensaje, minimo, maximo):
    while True:
        opcion = solicitar_entero(mensaje)
        if minimo <= opcion <= maximo:
            return opcion
        print(f"Error: Selecciona una opción entre {minimo} y {maximo}.")


# Solicita un texto (se devuelve sin espacios sobrantes; puede venir vacío).
def solicitar_texto(mensaje):
    return input(mensaje).strip()
