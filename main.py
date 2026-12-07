from paquetes import registrar, consultar, listar, modificar, eliminar, consultar_ruta_paquete, agregar_ruta, agregar_ubicacion
from rutas_y_ubicaciones import ubicaciones, rutas

def menu_paquetes():
    while True:
        print ("\n-------------------------------------------------")
        print (" MENÚ DE GESTIÓN DE PAQUETES".center(50))
        print ("-------------------------------------------------")
        print ("1. Registrar paquete \n2. Consultar paquete \
               \n3. Listar paquetes \n4. Modificar paquetes \n5. Eliminar paquete \
               \n0. Salir del menú")
        op_paquetes = input("\nSeleccione una opción: ")
        if op_paquetes == "1":
            id_, origen, destino = input("ID del paquete: "), input("Origen: "), input("Destino: ")
            prio = input("Prioridad del paquete (1: Estándar. 2: Exprés. 3: Urgente.): ")
            registrar(id_, origen, destino, int(prio) if prio.isdigit() else 0)
        elif op_paquetes == "2":
            consultar(input("ID del paquete: "))
        elif op_paquetes == "3":
            listar()
        elif op_paquetes == "4":
            id_, campo = input("ID  : "), input("Campo ( estado / prioridad / origen / destino ): ").strip()
            valor = input("Nuevo valor: ")
            modificar(id_, campo, int(valor) if campo == "prioridad" and valor.isdigit() else valor)  
        elif op_paquetes == "5":
            eliminar(input("ID del paquete a eliminar: "))
        elif op_paquetes == "0":
            break
        else:
            print ("Opción no válida.")   

def menu_rutas():
    while True:
        print ("\n-------------------------------------------------")
        print ("MENÚ DE GESTIÓN DE UBICACIONES Y RUTAS".center(50))
        print ("-------------------------------------------------")
        print ("1. Agregar Ubicación  \n2. Agregar ruta \n3. Mostrar rutas \
                \n4. Consultar todas las rutas \n5. Consultar ruta mas corta \
               \n0. Salir del menú")
        op_rutas = input("\nSeleccione una opción: ")
        if op_rutas == "1":
            agregar_ubicacion()
        elif op_rutas == "2":
            agregar_ruta()
        elif op_rutas == "3":
            rutas.mostrar_rutas()
        elif op_rutas == "4":
            ubicacion = input("ID de la ubicación: ").strip()
            rutas.consultar_rutas(ubicacion)
        elif op_rutas == "5":
            id_paquete = input("ID del paquete:")
            consultar_ruta_paquete(id_paquete)
        elif op_rutas == "0":
            break
        else:
            print ("Opción no válida.")    

def menu():
    while True:
        print ("-------------------------------------------------")
        print ("NEXLOGICTICS — MENÚ PRINCIPAL DEL SISTEMA".center(50))
        print ("-------------------------------------------------")
        print("1. Gestión de paquetes. \n2. Gestión de rutas. \n0. Salir del sistema.")
        op = input("\nSeleccione una opción: ")
        if op == "1":
            menu_paquetes()
        elif op == "2":
            menu_rutas()
        elif op == "0":
            print ("Gracias por utilizar NexLogistics. ¡Hasta pronto!")
            break
        else:
            print ("Opción no válida.")

if __name__ == "__main__":
    menu()