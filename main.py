from paquetes import registrar, consultar, listar, modificar, eliminar, consultar_ruta_paquete
from rutas_y_ubicaciones import ubicaciones, rutas
from manejo_de_excepciones import solicitar_opcion 

def menu_paquetes():
    while True:
        print ("\n-------------------------------------------------")
        print (" MENÚ DE GESTIÓN DE PAQUETES".center(50))
        print ("-------------------------------------------------")
        print ("1. Registrar paquete\n"
               "2. Consultar paquete\n"
               "3. Listar paquetes\n"
               "4. Modificar paquetes\n"
               "5. Eliminar paquete\n"
               "0. Salir del menú")
        op_paquetes = solicitar_opcion("\nSeleccione una opción: ", 0, 5)
        if op_paquetes == 1:
            id_, origen, destino = input("ID del paquete: "), input("Origen: "), input("Destino: ")
            prio = solicitar_opcion("Prioridad del paquete (1: Estándar. 2: Exprés. 3: Urgente.): ", 1, 3)
            registrar(id_, origen, destino, prio)
        elif op_paquetes == 2:
            consultar(input("ID del paquete: "))
        elif op_paquetes == 3:
            listar()
        elif op_paquetes == 4:
            id_ = input("ID del paquete: ")
            campo = input("Campo ( estado / prioridad / origen / destino ): ").strip().lower()
            if campo == "prioridad":
                valor = solicitar_opcion("Nueva prioridad (1: Estándar. 2: Exprés. 3: Urgente.): ", 1, 3)
            else:
                valor = input("Nuevo valor: ")
            modificar(id_, campo, valor)
        elif op_paquetes == 5:
            eliminar(input("ID del paquete a eliminar: "))
        else:
            break

def menu_rutas():
    while True:
        print ("\n-------------------------------------------------")
        print ("MENÚ DE GESTIÓN DE UBICACIONES Y RUTAS".center(50))
        print ("-------------------------------------------------")
        print ("1. Agregar ubicación\n"
               "2. Agregar ruta\n"
               "3. Mostrar rutas\n"
               "4. Consultar las rutas de una ubicación\n"
               "5. Consultar ruta más corta de un paquete\n"
               "6. Mostrar ubicaciones\n"
               "7. Eliminar ubicación\n"
               "8. Eliminar ruta\n"
               "0. Salir del menú")
        op_rutas = solicitar_opcion("\nSeleccione una opción: ", 0, 8)
        if op_rutas == 1:
            rutas.agregar_ubicacion()
        elif op_rutas == 2:
            rutas.agregar_ruta()
        elif op_rutas == 3:
            rutas.mostrar_rutas()
        elif op_rutas == 4:
            rutas.consultar_rutas(input("ID de la ubicación: ").strip().upper())
        elif op_rutas == 5:
            consultar_ruta_paquete(input("ID del paquete: "))
        elif op_rutas == 6:
            ubicaciones.mostrar()
        elif op_rutas == 7:
            rutas.eliminar_ubicacion(input("ID de la ubicación a eliminar: ").strip().upper())
        elif op_rutas == 8:
            rutas.eliminar_rutas()
        else:
            break

def menu():
    while True:
        print ("-------------------------------------------------")
        print ("NEXLOGISTICS — MENÚ PRINCIPAL DEL SISTEMA".center(50))
        print ("-------------------------------------------------")
        print ("1. Gestión de paquetes.\n"
               "2. Gestión de rutas.\n"
               "0. Salir del sistema.")
        op = solicitar_opcion("\nSeleccione una opción: ", 0, 2)
        if op == 1:
            menu_paquetes()
        elif op == 2:
            menu_rutas()
        else:
            print ("Gracias por utilizar NexLogistics. ¡Hasta pronto!")
            break

if __name__ == "__main__":
    menu()