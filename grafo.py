from tabla_hash import ubicaciones
from Archivos import crear_archivo, leer_archivo, agregar_linea

archivo_datos = "datos_rutas.txt"

class GrafoRutas:
    def __init__(self):
        self.grafo = {}
        self.cargar_rutas()

    def guardar_rutas(self):
        crear_archivo(archivo_datos)

        for origen, conexiones in self.grafo.items():
            for destino, peso in conexiones:
                if origen < destino:
                    agregar_linea(archivo_datos, origen + " —> " + destino + " —— " + str(peso) + "km")

    def cargar_rutas(self):
        try:
            with open(archivo_datos, 'r') as archivo:
                for linea in archivo:
                    origen, destino, peso = linea.strip().split(" —— ")
                    peso = float(peso)

                    if ubicaciones.buscar(origen) is not None and ubicaciones.buscar(destino) is not None:

                        if origen not in self.grafo:
                            self.grafo[origen] = []

                        if destino not in self.grafo:
                            self.grafo[destino] = []

                        self.grafo[origen].append((destino, peso))
                        self.grafo[destino].append((origen, peso))

        except FileNotFoundError:
            pass

    def agregar_ubicacion(self):
        clave = input("ID de ubicación: ").strip().upper()
        nombre = input("Nombre de ubicación: ").strip()

        if clave and nombre:
            if ubicaciones.buscar(clave) is not None:
                print ("La ubicación ya existe.")
            else:
                ubicaciones.insertar(clave, nombre)
                self.grafo[clave] = []
        else:
            print ("Datos inválidos.")

    def eliminar_ubicacion(self, ubicacion):
        if ubicacion not in self.grafo:
            print ("Ubicación no registrada.")
            return

        for vecino in self.grafo[ubicacion]:
            destino = vecino[0]

            for ruta in self.grafo[destino][:]:
                if ruta[0] == ubicacion:
                    self.grafo[destino].remove(ruta)

        self.grafo.pop(ubicacion)
        print ("Ubicación eliminada.")

    def agregar_ruta(self):
        origen = input("ID de origen: ").strip().upper()
        destino = input("ID de destino: ").strip().upper()

        if ubicaciones.buscar(origen) is not None and ubicaciones.buscar(destino) is not None:
            try:
                peso = float(input("Distancia en kilómetros: "))

                if origen not in self.grafo or destino not in self.grafo:
                    print("Ubicación no encontrada.")
                    return

                if origen == destino or peso <= 0:
                    print("Ruta o distancia inválida.")
                    return

                for vecino, km in self.grafo[origen]:
                    if vecino == destino:
                        print("La ruta ya existe.")
                        return

                self.grafo[origen].append((destino, peso))
                self.grafo[destino].append((origen, peso))
                self.guardar_rutas()
                print("Ruta agregada exitosamente.")

            except ValueError:
                print("Distancia inválida.")
        else:
            print("Una o ambas ubicaciones no existen.")

    def consultar_rutas(self, ubicacion):
        if ubicacion not in self.grafo:
            print("Ubicación no encontrada.")
            return

        print("\nRUTAS DISPONIBLES")
        if not self.grafo[ubicacion]:
            print("Esta ubicación no tiene conexiones.")
            return

        for destino, peso in self.grafo[ubicacion]:
            print(destino, "—", peso, "km")

    def mostrar_rutas(self):
        for origen, conexiones in self.grafo.items():
            print(origen, ":", conexiones)

    def eliminar_rutas(self):
        origen = input("ID de origen: ").strip().upper()
        destino = input("ID de destino: ").strip().upper()

        if origen not in self.grafo or destino not in self.grafo:
            print("Ubicación no encontrada.")
            return

        for ruta in self.grafo[origen][:]:
            if ruta[0] == destino:
                self.grafo[origen].remove(ruta)

        for ruta in self.grafo[destino][:]:
            if ruta[0] == origen:
                self.grafo[destino].remove(ruta)

        print("Ruta eliminada.")
        self.guardar_rutas()

    def ruta_mas_corta(self, origen, destino):
        if origen not in self.grafo or destino not in self.grafo:
            print ("Ubicación no encontrada.")
            return None
        
        distancias = {}
        anteriores = {}
        visitados = []

        for ubicacion in self.grafo:
            distancias[ubicacion] = float("inf")
        distancias[origen] = 0

        while len(visitados) < len(self.grafo):
            menor = float("inf")
            actual = None
            for ubicacion in self.grafo:
                if ubicacion not in visitados:
                    if distancias[ubicacion] < menor:
                        menor = distancias[ubicacion]
                        actual = ubicacion

            if actual is None:
                break
            visitados.append(actual)
            if actual == destino:
                break

            for vecino, peso in self.grafo[actual]:
                n_distancia = distancias[actual] + peso
                if n_distancia < distancias[vecino]:
                    distancias[vecino] = n_distancia
                    anteriores[vecino] = actual

        if distancias[destino] == float("inf"):
            print ("No existe una ruta disponible.")
            return None

        ruta = []
        actual = destino

        while actual != origen:
            ruta.append(actual)
            actual = anteriores[actual]

        ruta.append(origen)
        ruta.reverse()

        print("\nRUTA MÁS CORTA")
        print(" -> ".join(ruta))
        print("Distancia total:", distancias[destino], "km")

        return ruta, distancias[destino]

rutas = GrafoRutas()    