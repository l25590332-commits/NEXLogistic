from tabla_hash import ubicaciones
from Archivos import crear_archivo, leer_archivo, agregar_linea
from manejo_de_excepciones import dato_no_encontrado, dato_duplicado, solicitar_decimal

archivo_datos = "datos_rutas.txt"

class GrafoRutas:
    """
    gestiona las ubicaciones y sus conexiones mediante un grafo.
    """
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
        """
        registra una nueva ubicación en el grafo.
        — complejidad temporal promedio: O(1).
        """
        clave = input("ID de ubicación: ").strip().upper()
        nombre = input("Nombre de ubicación: ").strip()

        if clave and nombre:
            if ubicaciones.buscar(clave) is not None:
                dato_duplicado("Ubicación", clave)
            else:
                ubicaciones.insertar(clave, nombre)
                self.grafo[clave] = []
        else:
            print("Datos inválidos.")

    def eliminar_ubicacion(self, ubicacion):
        """
        elimina una ubicación del grafo y todas las conexiones que tenía.
        — complejidad temporal: O(V²) en el peor caso.
        """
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
        """
        agrega una conexión entre dos ubicaciones.
        — complejidad temporal: O(V) en el peor caso.
        """
        origen = input("ID de origen: ").strip().upper()
        destino = input("ID de destino: ").strip().upper()

        if ubicaciones.buscar(origen) is None:
            dato_no_encontrado("Ubicación", origen)
            return

        if ubicaciones.buscar(destino) is None:
            dato_no_encontrado("Ubicación", destino)
            return

        if origen not in self.grafo or destino not in self.grafo:
            dato_no_encontrado("Ubicación", origen)
            return

        if origen == destino:
            print("Ruta inválida.")
            return

        peso = solicitar_decimal("Distancia en kilómetros: ")

        for vecino, km in self.grafo[origen]:
            if vecino == destino:
                dato_duplicado("Ruta", origen + " - " + destino)
                return

        self.grafo[origen].append((destino, peso))
        self.grafo[destino].append((origen, peso))
        self.guardar_rutas()

        print("Ruta agregada exitosamente.")

    def consultar_rutas(self, ubicacion):
        """
        consulta y muestra las conexiones de una ubicación.
        — complejidad temporal: O(V) en el peor caso.
        """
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
        """
        muestra todas las ubicaciones y sus conexiones.
        complejidad temporal: O(V + E).
        """
        for origen, conexiones in self.grafo.items():
            print(origen, ":", conexiones)

    def eliminar_rutas(self):
        """
        elimina una ruta: la conexión entre dos ubicaciones.
        — complejidad temporal: O(V) en el peor caso.
        """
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
        """
        encuentra la ruta de menor distancia entre dos ubicaciones mediante el algoritmo de Dijkstra.
        — complejidad temporal: O(V² + E).
        """
        # verificamos que exista la ubicación
        if origen not in self.grafo or destino not in self.grafo:
            print ("Ubicación no encontrada.")
            return None

        distancias = {}    # distancia minima desde el origen
        anteriores = {}    # ubicación anterior en la ruta mas corta
        visitados = []     # ubicaciones ya visitadas

        # inicia todas nuestras distancias con infinito
        for ubicacion in self.grafo:
            distancias[ubicacion] = float("inf")
        distancias[origen] = 0

        # lo repite mientras haya ubicaciones que visitar
        while len(visitados) < len(self.grafo):
            menor = float("inf")    # distancia
            actual = None           # ubicación
            # buscamos la ubicacion no visitada con la menor distancia
            for ubicacion in self.grafo:
                if ubicacion not in visitados:
                    if distancias[ubicacion] < menor:
                        menor = distancias[ubicacion]
                        actual = ubicacion

            # terminamos el recorrido si no hay otra ubicacion
            if actual is None:
                break
            # marcamos la ubicacion como visitada
            visitados.append(actual)
            # termina la busqueda cuando llega al destino
            if actual == destino:
                break

            # recorremos las conexiones de la ubi actual
            for vecino, peso in self.grafo[actual]:
                n_distancia = distancias[actual] + peso
                if n_distancia < distancias[vecino]:
                    distancias[vecino] = n_distancia
                    anteriores[vecino] = actual

        # comprobamos que el destino no tiene mas rutas disponibles
        if distancias[destino] == float("inf"):
            print ("No existe una ruta disponible.")
            return None

        ruta = []
        actual = destino

        # retrocedemos por las ubicaciones anteriores hasta llegar al origen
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