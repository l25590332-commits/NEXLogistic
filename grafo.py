from tabla_hash import ubicaciones, TablaHash, ordenar_lista
from Archivos import leer_lineas, escribir_lineas
from manejo_de_excepciones import dato_no_encontrado, dato_duplicado, dato_invalido

archivo_datos = "datos_rutas.txt"
INFINITO = float("inf")

def _normalizar(texto):
    """Devuelve el ID limpio y en mayúsculas."""
    if not isinstance(texto, str):
        return ""
    return texto.strip().upper()

def _peso_valido(peso):
    """True si el peso es un número real mayor que cero."""
    if isinstance(peso, bool):
        return False
    if not isinstance(peso, int) and not isinstance(peso, float):
        return False
    return peso > 0 and peso < INFINITO


def _nombre(clave):
    """'A (Almacén)' para mostrar en pantalla."""
    nombre = ubicaciones.buscar(clave)
    if nombre is None:
        return clave
    return clave + " (" + nombre + ")"


class GrafoRutas:
    """Gestiona las ubicaciones y sus conexiones mediante un grafo."""

    def __init__(self):
        self.adyacencia = TablaHash()
        self.cargar_rutas()

    # Busca la conexión origen a destino.
    def _buscar_conexion(self, origen, destino):
        for conexion in self.adyacencia.buscar(origen):
            if conexion[0] == destino:
                return conexion
        return None

    # Quita de la lista de origen toda conexión hacia destino.
    def _quitar_conexion(self, origen, destino):
        lista = self.adyacencia.buscar(origen)
        quitada = False
        for i in range(len(lista) - 1, -1, -1):
            if lista[i][0] == destino:
                lista.pop(i)
                quitada = True
        return quitada

    # Conecta en ambos sentidos. O(1)
    def _conectar(self, origen, destino, peso):
        self.adyacencia.buscar(origen).append([destino, peso])
        self.adyacencia.buscar(destino).append([origen, peso])

    # Reescribe datos_rutas.txt, O(V² + E)
    def guardar_rutas(self):
        lineas = []
        for origen in ordenar_lista(self.adyacencia.claves()):
            for conexion in self.adyacencia.buscar(origen):
                if origen < conexion[0]:
                    lineas.append(origen + "|" + conexion[0] + "|" + str(conexion[1]))
        try:
            escribir_lineas(archivo_datos, lineas)
            return True
        except IOError:
            dato_invalido("no se pudo guardar el archivo de rutas; los cambios solo están en memoria.")
            return False

    # Carga al iniciar: primero TODAS las ubicaciones (aunque no tengan
    # rutas) y luego las rutas válidas. Omite líneas dañadas. O(V + E²)
    def cargar_rutas(self):
        for clave in ubicaciones.claves():
            self.adyacencia.insertar(clave, [])

        omitidas = 0
        for linea in leer_lineas(archivo_datos):
            partes = linea.split("|")
            if len(partes) != 3:
                omitidas = omitidas + 1
                continue

            origen = _normalizar(partes[0])
            destino = _normalizar(partes[1])
            try:
                peso = float(partes[2])
            except ValueError:
                omitidas = omitidas + 1
                continue

            if (not _peso_valido(peso) or origen == destino
                    or not self.adyacencia.existe(origen)
                    or not self.adyacencia.existe(destino)
                    or self._buscar_conexion(origen, destino) is not None):
                omitidas = omitidas + 1
                continue

            self._conectar(origen, destino, peso)

        if omitidas > 0:
            dato_invalido(f"se omitieron {omitidas} línea(s) dañadas de {archivo_datos}.")

    # Registra una ubicación nueva. Devuelve True si se registró. O(1) promedio.
    def agregar_ubicacion(self, clave, nombre):
        clave = _normalizar(clave)
        if ubicaciones.insertar(clave, nombre):
            self.adyacencia.insertar(clave, [])
            return True
        return False

    # Elimina una ubicación, todas sus conexiones y su registro. O(V + grado²)
    def eliminar_ubicacion(self, ubicacion):
        ubicacion = _normalizar(ubicacion)
        if not self.adyacencia.existe(ubicacion):
            dato_no_encontrado("Ubicación", ubicacion)
            return False

        for conexion in self.adyacencia.buscar(ubicacion):
            self._quitar_conexion(conexion[0], ubicacion)

        self.adyacencia.eliminar(ubicacion)
        ubicaciones.eliminar_ubicacion(ubicacion)
        self.guardar_rutas()
        print("Ubicación eliminada.")
        return True

    # ---------- rutas ----------

    # Agrega una conexión entre dos ubicaciones. O(V) en el peor caso.
    def agregar_ruta(self, origen, destino, peso):
        origen = _normalizar(origen)
        destino = _normalizar(destino)

        if not self.adyacencia.existe(origen):
            dato_no_encontrado("Ubicación", origen)
            return False
        if not self.adyacencia.existe(destino):
            dato_no_encontrado("Ubicación", destino)
            return False
        if origen == destino:
            dato_invalido("una ruta necesita dos ubicaciones distintas.")
            return False
        if self._buscar_conexion(origen, destino) is not None:
            dato_duplicado("Ruta", origen + " - " + destino)
            return False
        if not _peso_valido(peso):
            dato_invalido("la distancia debe ser un número mayor que cero.")
            return False

        self._conectar(origen, destino, float(peso))
        self.guardar_rutas()
        print("Ruta agregada exitosamente.")
        return True

    # Muestra las conexiones de una ubicación.
    def consultar_rutas(self, ubicacion):
        ubicacion = _normalizar(ubicacion)
        if not self.adyacencia.existe(ubicacion):
            dato_no_encontrado("Ubicación", ubicacion)
            return False

        print("\nRUTAS DISPONIBLES desde", _nombre(ubicacion))
        conexiones = self.adyacencia.buscar(ubicacion)
        if len(conexiones) == 0:
            print("Esta ubicación no tiene conexiones.")
            return True

        for conexion in conexiones:
            print(_nombre(conexion[0]), "—", conexion[1], "km")
        return True

    # Muestra todas las ubicaciones con sus conexiones. O(V² + E)
    def mostrar_rutas(self):
        if self.adyacencia.total == 0:
            print("No hay ubicaciones registradas.")
            return
        for origen in ordenar_lista(self.adyacencia.claves()):
            partes = []
            for conexion in self.adyacencia.buscar(origen):
                partes.append(conexion[0] + " " + str(conexion[1]) + " km")
            if len(partes) == 0:
                print(_nombre(origen) + ": sin conexiones")
            else:
                print(_nombre(origen) + ": " + ", ".join(partes))

    # Elimina la conexión entre dos ubicaciones. O(V)
    def eliminar_ruta(self, origen, destino):
        origen = _normalizar(origen)
        destino = _normalizar(destino)

        if not self.adyacencia.existe(origen):
            dato_no_encontrado("Ubicación", origen)
            return False
        if not self.adyacencia.existe(destino):
            dato_no_encontrado("Ubicación", destino)
            return False
        if self._buscar_conexion(origen, destino) is None:
            dato_no_encontrado("Ruta", origen + " - " + destino)
            return False

        self._quitar_conexion(origen, destino)
        self._quitar_conexion(destino, origen)
        self.guardar_rutas()
        print("Ruta eliminada.")

    # Ruta de menor distancia entre dos ubicaciones.
    # Devuelve [lista_de_IDs, distancia] o None si no hay ruta.
    # Complejidad: O(V² + E). Se usa una lista de booleanos para "visitado"
    # (la versión anterior buscaba en una lista de visitados y costaba O(V³)).
    def ruta_mas_corta(self, origen, destino):
        origen = _normalizar(origen)
        destino = _normalizar(destino)

        if not self.adyacencia.existe(origen):
            dato_no_encontrado("Ubicación", origen)
            return None
        if not self.adyacencia.existe(destino):
            dato_no_encontrado("Ubicación", destino)
            return None

        nodos = self.adyacencia.claves()
        cantidad = len(nodos)

        # posición de cada ubicación en las listas paralelas
        posicion = TablaHash()
        distancias = []
        anteriores = []
        visitados = []
        for i in range(cantidad):
            posicion.insertar(nodos[i], i)
            distancias.append(INFINITO)
            anteriores.append(-1)
            visitados.append(False)

        distancias[posicion.buscar(origen)] = 0

        for paso in range(cantidad):
            # ubicación no visitada con la menor distancia
            actual = -1
            menor = INFINITO
            for i in range(cantidad):
                if not visitados[i] and distancias[i] < menor:
                    menor = distancias[i]
                    actual = i

            if actual == -1:
                break
            visitados[actual] = True
            if nodos[actual] == destino:
                break

            for conexion in self.adyacencia.buscar(nodos[actual]):
                vecino = posicion.buscar(conexion[0])
                nueva = distancias[actual] + conexion[1]
                if nueva < distancias[vecino]:
                    distancias[vecino] = nueva
                    anteriores[vecino] = actual

        indice_destino = posicion.buscar(destino)
        if distancias[indice_destino] == INFINITO:
            print("No existe una ruta disponible.")
            return None

        # se reconstruye el camino hacia atrás y se invierte
        ruta = []
        actual = indice_destino
        while actual != -1:
            ruta.append(nodos[actual])
            actual = anteriores[actual]
        ruta.reverse()

        nombres = []
        for clave in ruta:
            nombres.append(_nombre(clave))

        print("\nRUTA MÁS CORTA")
        print(" -> ".join(nombres))
        print("Distancia total:", distancias[indice_destino], "km")

        return [ruta, distancias[indice_destino]]


rutas = GrafoRutas()
