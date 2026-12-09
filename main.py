# ============================================================
# NEXLOGISTICS — MENÚS DEL SISTEMA
# ============================================================
from paquetes import (registrar, consultar, listar, modificar, eliminar,
                      consultar_ruta_paquete, ESTADOS)
from grafo import rutas
from tabla_hash import ubicaciones
from cola_prioridad import ColaPrioridad
from manejo_de_excepciones import solicitar_opcion, solicitar_decimal

cola = ColaPrioridad()


def menu_paquetes():
    while True:
        print("\n-------------------------------------------------")
        print(" MENÚ DE GESTIÓN DE PAQUETES".center(50))
        print("-------------------------------------------------")
        print("1. Registrar paquete\n"
              "2. Consultar paquete\n"
              "3. Listar paquetes\n"
              "4. Modificar paquetes\n"
              "5. Eliminar paquete\n"
              "0. Salir del menú")
        op = solicitar_opcion("\nSeleccione una opción: ", 0, 5)
        if op == 1:
            id_ = input("ID del paquete: ")
            origen = input("Origen: ")
            destino = input("Destino: ")
            prio = solicitar_opcion("Prioridad del paquete (1: Estándar. 2: Exprés. 3: Urgente.): ", 1, 3)
            registrar(id_, origen, destino, prio)
        elif op == 2:
            consultar(input("ID del paquete: "))
        elif op == 3:
            listar()
        elif op == 4:
            id_ = input("ID del paquete: ")
            campo = input("Campo ( estado / prioridad / origen / destino ): ").strip().lower()
            if campo == "prioridad":
                valor = solicitar_opcion("Nueva prioridad (1: Estándar. 2: Exprés. 3: Urgente.): ", 1, 3)
            elif campo == "estado":
                # se elige por número para no tener que escribir el texto exacto
                for i in range(len(ESTADOS)):
                    print(str(i + 1) + ". " + ESTADOS[i])
                valor = ESTADOS[solicitar_opcion("Nuevo estado: ", 1, len(ESTADOS)) - 1]
            else:
                valor = input("Nuevo valor: ")
            modificar(id_, campo, valor)
        elif op == 5:
            eliminar(input("ID del paquete a eliminar: "))
        else:
            break


def menu_rutas():
    while True:
        print("\n-------------------------------------------------")
        print("MENÚ DE GESTIÓN DE UBICACIONES Y RUTAS".center(50))
        print("-------------------------------------------------")
        print("1. Agregar ubicación\n"
              "2. Agregar ruta\n"
              "3. Mostrar rutas\n"
              "4. Consultar las rutas de una ubicación\n"
              "5. Consultar ruta más corta de un paquete\n"
              "6. Mostrar ubicaciones\n"
              "7. Eliminar ubicación\n"
              "8. Eliminar ruta\n"
              "9. Consultar ruta más corta entre dos ubicaciones\n"
              "0. Salir del menú")
        op = solicitar_opcion("\nSeleccione una opción: ", 0, 9)
        if op == 1:
            clave = input("ID de ubicación: ")
            nombre = input("Nombre de ubicación: ")
            rutas.agregar_ubicacion(clave, nombre)
        elif op == 2:
            origen = input("ID de origen: ")
            destino = input("ID de destino: ")
            # se valida primero que existan, para no pedir la distancia en vano
            if rutas.adyacencia.existe(origen.strip().upper()) and rutas.adyacencia.existe(destino.strip().upper()):
                peso = solicitar_decimal("Distancia en kilómetros: ")
            else:
                peso = 0
            rutas.agregar_ruta(origen, destino, peso)
        elif op == 3:
            rutas.mostrar_rutas()
        elif op == 4:
            rutas.consultar_rutas(input("ID de la ubicación: "))
        elif op == 5:
            consultar_ruta_paquete(input("ID del paquete: "))
        elif op == 6:
            ubicaciones.mostrar()
        elif op == 7:
            rutas.eliminar_ubicacion(input("ID de la ubicación a eliminar: "))
        elif op == 8:
            origen = input("ID de origen: ")
            destino = input("ID de destino: ")
            rutas.eliminar_ruta(origen, destino)
        elif op == 9:
            origen = input("ID de origen: ")
            destino = input("ID de destino: ")
            rutas.ruta_mas_corta(origen, destino)
        else:
            break


def menu_cola():
    while True:
        print("\n-------------------------------------------------")
        print("MENÚ DE COLA DE PRIORIDAD".center(50))
        print("-------------------------------------------------")
        print("1. Agregar paquete a la cola\n"
              "2. Ver siguiente paquete\n"
              "3. Atender siguiente paquete\n"
              "4. Mostrar cola\n"
              "5. Cantidad de paquetes en la cola\n"
              "0. Salir del menú")
        op = solicitar_opcion("\nSeleccione una opción: ", 0, 5)
        if op == 1:
            cola.encolar(input("ID del paquete: "))
        elif op == 2:
            cola.ver_siguiente()
        elif op == 3:
            cola.desencolar()
        elif op == 4:
            cola.mostrar_cola()
        elif op == 5:
            print("Paquetes en cola:", cola.cantidad())
        else:
            break


def menu():
    while True:
        print("\n-------------------------------------------------")
        print("NEXLOGISTICS — MENÚ PRINCIPAL DEL SISTEMA".center(50))
        print("-------------------------------------------------")
        print("1. Gestión de paquetes.\n"
              "2. Gestión de rutas.\n"
              "3. Cola de prioridad.\n"
              "0. Salir del sistema.")
        op = solicitar_opcion("\nSeleccione una opción: ", 0, 3)
        if op == 1:
            menu_paquetes()
        elif op == 2:
            menu_rutas()
        elif op == 3:
            menu_cola()
        else:
            print("Gracias por utilizar NexLogistics. ¡Hasta pronto!")
            break


if __name__ == "__main__":
    # Ctrl+C o fin de la entrada cierran el sistema sin mostrar un traceback.
    try:
        menu()
    except EOFError:
        print("\nEntrada finalizada. Sistema cerrado.")
    except KeyboardInterrupt:
        print("\nSistema cerrado por el usuario.")
