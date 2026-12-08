from tabla_hash import ubicaciones
from manejo_archivos import crear_archivo, leer_archivo, agregar_linea

archivo_de_datos = "datos_rutas.txt"
archivo_del_historial = "historial_rutas.txt"

class GrafoRutas:
    def __init__(self):
        self.grafo = {}

    def agregar_ubicacion(self):
        clave = input("ID de ubicación: ").strip().upper()
        nombre = input("Nombre de ubicación: ").strip()

        if clave and nombre:
            if ubicaciones.buscar(clave) is not None:
                print("La ubicación ya existe.")
            else:
                ubicaciones.insertar(clave, nombre)
                self.grafo[clave] = []
        else:
            print("Datos inválidos.")

    def eliminar_ubicacion(self, ubicacion):
        if ubicacion not in self.grafo:
            print("Ubicación no registrada.")
            return

        for vecino, peso in self.grafo[ubicacion]:
            self.grafo[vecino] = [
                (destino, distancia)
                for destino, distancia in self.grafo[vecino]
                if destino != ubicacion
            ]

        del self.grafo[ubicacion]
        print("Ubicación eliminada.")

    def agregar_ruta(self):
        origen = input("ID de origen: ").strip().upper()
        destino = input("ID de destino: ").strip().upper()

        if ubicaciones.buscar(origen) is not None and ubicaciones.buscar(destino) is not None:
            try:
                peso = float(input("Kilómetros recorridos: "))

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
            print(destino, "-", peso, "km")

    def mostrar_rutas(self):
        for origen, conexiones in self.grafo.items():
            print(origen, ":", conexiones)

    def eliminar_rutas(self):
        origen = input("ID de origen: ").strip().upper()
        destino = input("ID de destino: ").strip().upper()

        if origen not in self.grafo or destino not in self.grafo:
            print("Ubicación no encontrada.")
            return

        self.grafo[origen] = [
            (vecino, peso)
            for vecino, peso in self.grafo[origen]
            if vecino != destino
        ]

        self.grafo[destino] = [
            (vecino, peso)
            for vecino, peso in self.grafo[destino]
            if vecino != origen
        ]

        print("Ruta eliminada.")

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

    def guardar_datos(self):
        lineas = []
        for clave in self.grafo:
            lineas.append("Ubicación " + clave + " —— " + str(ubicaciones.buscar(clave)))

        for origen in self.grafo:
            for destino, peso in self.grafo[origen]:
                if origen < destino:
                    lineas.append("Ruta " + origen + " —> " + destino + "|" + str(peso)"km")

        if crear_archivo(archivo_de_datos, lineas):
            print("Datos guardados.")

    def cargar_datos(self):
        lineas = leer_archivo(archivo_de_datos)

        if lineas is None:
            return

        for linea in lineas:
            partes = linea.split("|")

            if partes[0] == "U" and len(partes) == 3:
                ubicaciones.tabla[partes[1]] = partes[2]
                self.grafo[partes[1]] = []

            elif partes[0] == "R" and len(partes) == 4:
                origen = partes[1]
                destino = partes[2]
                peso = float(partes[3])

                if origen in self.grafo and destino in self.grafo:
                    self.grafo[origen].append((destino, peso))
                    self.grafo[destino].append((origen, peso))

        print("Datos cargados.")

    def guardar_historial(self, ruta, distancia):
        agregar_linea(archivo_del_historial, " -> ".join(ruta) + " | " + str(distancia) + " km")

rutas = GrafoRutas()    