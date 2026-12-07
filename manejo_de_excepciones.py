# Esta librería sirve para mostrar mensajes de error
# y evitar repetir las mismas instrucciones en otros archivos.


# Funcion para avisar cuando un dato no se encuentra
#Dato: dato que se busca (por ejemplo, "Paquete")
#Clave: la Clave,folio,codigo del dato que se busca
def dato_no_encontrado(Dato, Clave):
    # Muestra el Dato de dato y su Clave
    print(f"Error: {Dato} '{Clave}' no encontrado.")


# Funcion para avisar cuando un dato ya existe
def dato_duplicado(Dato, Clave):
    # Muestra un mensaje indicando que el dato ya esta registrado
    print(f"Error: {Dato} '{Clave}' ya existe.")


# Funcion para mostrar un mensaje cuando un dato es incorrecto
def dato_invalido(mensaje):
    # Imprime el mensaje de error que se recibe
    print(f"Error: {mensaje}")


# Funcion para solicitar un numero entero al usuario
def solicitar_entero(mensaje):
    # Repite la solicitud hasta que se introduzca un numero correcto
    while True:
        try:
            # Pide un dato y lo convierte a numero entero
            return int(input(mensaje))

        # Si el usuario escribe algo que no es un numero entero
        except ValueError:
            # Muestra un mensaje indicando el error
            print("Error: Debes introducir un número entero.")


# Funcion para solicitar un numero decimal al usuario
def solicitar_decimal(mensaje):
    # Repite la solicitud hasta recibir un valor correcto
    while True:
        try:
            # Pide un dato y lo convierte a numero decimal
            valor = float(input(mensaje))

            # Comprueba que el valor sea mayor que cero
            if valor <= 0:
                # Muestra un mensaje si el valor es cero o negativo
                print("Error: El valor debe ser mayor que cero.")

                # Vuelve a solicitar el dato
                continue

            # Si el valor es correcto, lo devuelve
            return valor

        # Si el usuario escribe algo que no es un numero
        except ValueError:
            # Muestra un mensaje indicando que el dato es incorrecto
            print("Error: Debes introducir un número válido.")


# Funcion para solicitar una opcion dentro de un rango permitido
def solicitar_opcion(mensaje, min, max):
    # Repite la solicitud hasta que se elija una opcion permitida
    while True:

        # Solicita un numero entero al usuario
        opcion = solicitar_entero(mensaje)

        # Comprueba que la opcion este entre el minimo y el maximo
        if min <= opcion <= max:
            # Si esta dentro del rango, devuelve la opcion
            return opcion

        # Si la opcion esta fuera del rango, muestra un mensaje
        print(f"Error: Selecciona una opción entre {min} y {max}.") 