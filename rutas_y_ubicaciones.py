class TablaHashUbicaciones:
    def __init__(self):
        self.tabla = {}

    def insertar(self, clave, ubicacion):
        if clave in self.tabla:
            print("La ubicación ya existe")
        else:
            self.tabla[clave] = ubicacion
            print("Ubicación agregada exitosamente ")

    def buscar(self, clave):
        return self.tabla.get(clave)

    def buscar_id(self, nombre):
        for clave, ubicacion in self.tabla.items():
            if ubicacion.lower() == nombre.strip().lower():
                return clave
        return None

    def mostrar(self):
        for clave, ubicacion in self.tabla.items():
            print(clave, ":", ubicacion)

class GrafoRutas:
    def __init__(self):
        self.grafo = {}

    def agregar_ubicacion(self, ubicacion):
        if ubicacion not in self.grafo:
            self.grafo[ubicacion] = []

    def agregar_ruta(self, origen, destino, peso):
        if origen not in self.grafo or destino not in self.grafo:
            print("Ubicación no encontrada.")
            return
        if origen == destino or peso <= 0:
            print("Ruta o distancia inválida.")
            return
        if destino in self.grafo[origen]:
            print("La ruta ya existe.")
            return

        self.grafo[origen].append((destino, peso))
        self.grafo[destino].append((origen, peso))
        print("Ruta agregada exitosamente.")

    def consultar_rutas(self, ubicacion):
        if ubicacion not in self.grafo:
            print("Ubicación no encontrada.")
            return

        print("\nRUTAS DISPONIBLES")
        if not self.grafo[ubicacion]:
            print("Esta ubicación no tiene conexiones.")
            return

        for destino, peso in self.grafo[ubicacion]:
            print(destino, "-", peso, "km")

    def mostrar_rutas(self):
        for origen, conexiones in self.grafo.items():
            print(origen, ":", conexiones)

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

ubicaciones = TablaHashUbicaciones()
rutas = GrafoRutas()
