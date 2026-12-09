# ============================================================
# TABLAS HASH IMPLEMENTADAS A MANO (sin diccionarios de Python)
# ============================================================
# Estructura: una lista de "cubetas"; cada cubeta es una lista de
# entradas [clave, valor]. La posición de la cubeta sale de una función
# hash calculada con los caracteres de la clave.
#
# Notación Big-O (n = entradas, m = cubetas):
#   insertar / buscar / eliminar -> O(1) promedio, O(n) peor caso.
#   La tabla se agranda sola (rehash) cuando n > 2m, para que las
#   cubetas sigan cortas.

from Archivos import leer_lineas, escribir_lineas, agregar_linea
from manejo_de_excepciones import dato_duplicado, dato_invalido

ARCHIVO_UBICACIONES = "ubicaciones.txt"


# Ordena una lista de textos (insertion sort). Complejidad: O(n²).
def ordenar_lista(lista):
    for i in range(1, len(lista)):
        actual = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > actual:
            lista[j + 1] = lista[j]
            j = j - 1
        lista[j + 1] = actual
    return lista


class TablaHash:
    """Tabla hash genérica con encadenamiento (listas de listas)."""

    def __init__(self, tamano=17):
        self.tamano = tamano
        self.total = 0
        self.cubetas = []
        for i in range(tamano):
            self.cubetas.append([])

    # Función hash. Complejidad: O(L), L = largo de la clave (constante).
    def _indice(self, clave):
        suma = 0
        for caracter in str(clave):
            suma = (suma * 31 + ord(caracter)) % self.tamano
        return suma

    # Devuelve la entrada [clave, valor] o None. O(1) promedio.
    def _entrada(self, clave):
        for entrada in self.cubetas[self._indice(clave)]:
            if entrada[0] == clave:
                return entrada
        return None

    # Duplica el tamaño y recoloca todas las entradas. O(n).
    def _redimensionar(self):
        viejas = self.cubetas
        self.tamano = self.tamano * 2 + 1
        self.cubetas = []
        for i in range(self.tamano):
            self.cubetas.append([])
        for cubeta in viejas:
            for entrada in cubeta:
                self.cubetas[self._indice(entrada[0])].append(entrada)

    # Inserta. Devuelve True si fue nueva, False si la clave ya existía.
    def insertar(self, clave, valor):
        if self._entrada(clave) is not None:
            return False
        self.cubetas[self._indice(clave)].append([clave, valor])
        self.total = self.total + 1
        if self.total > self.tamano * 2:
            self._redimensionar()
        return True

    # Devuelve el valor o None si no existe.
    def buscar(self, clave):
        entrada = self._entrada(clave)
        if entrada is None:
            return None
        return entrada[1]

    def existe(self, clave):
        return self._entrada(clave) is not None

    # Elimina. Devuelve True si existía.
    def eliminar(self, clave):
        cubeta = self.cubetas[self._indice(clave)]
        for i in range(len(cubeta)):
            if cubeta[i][0] == clave:
                cubeta.pop(i)
                self.total = self.total - 1
                return True
        return False

    # Lista de [clave, valor] de toda la tabla (orden interno). O(n + m).
    def entradas(self):
        lista = []
        for cubeta in self.cubetas:
            for entrada in cubeta:
                lista.append(entrada)
        return lista

    # Lista de claves (orden interno). O(n + m).
    def claves(self):
        lista = []
        for entrada in self.entradas():
            lista.append(entrada[0])
        return lista


class TablaHashUbicaciones(TablaHash):
    """Ubicaciones del sistema: ID -> nombre. Se guarda en ubicaciones.txt
    con una línea por ubicación:  ID : Nombre"""

    def __init__(self):
        TablaHash.__init__(self)
        self.cargar_datos()

    # Lee el archivo al iniciar. Ignora líneas mal formadas. O(n)
    def cargar_datos(self):
        for linea in leer_lineas(ARCHIVO_UBICACIONES):
            if " : " in linea:
                partes = linea.split(" : ", 1)
                clave = partes[0].strip().upper()
                nombre = partes[1].strip()
                if clave != "" and nombre != "":
                    TablaHash.insertar(self, clave, nombre)

    # Reescribe el archivo completo con las ubicaciones actuales. O(n²)
    # (por el ordenamiento de las claves).
    def guardar_datos(self):
        lineas = []
        for clave in ordenar_lista(self.claves()):
            lineas.append(clave + " : " + self.buscar(clave))
        try:
            escribir_lineas(ARCHIVO_UBICACIONES, lineas)
            return True
        except IOError:
            dato_invalido("no se pudo guardar el archivo de ubicaciones.")
            return False

    # Registra una ubicación nueva. Devuelve True si se registró. O(1) promedio.
    def insertar(self, clave, nombre):
        if not isinstance(clave, str) or not isinstance(nombre, str):
            dato_invalido("el ID y el nombre de la ubicación deben ser texto.")
            return False

        clave = clave.strip().upper()
        nombre = nombre.strip()

        if clave == "" or nombre == "":
            dato_invalido("el ID y el nombre de la ubicación no pueden estar vacíos.")
            return False

        # estos símbolos romperían el formato de los archivos
        if " " in clave or ":" in clave or "|" in clave:
            dato_invalido("el ID no puede contener espacios, ':' ni '|'.")
            return False

        if self.existe(clave):
            dato_duplicado("Ubicación", clave)
            return False

        # Primero se guarda en el archivo; si falla, la memoria no cambia.
        try:
            agregar_linea(ARCHIVO_UBICACIONES, clave + " : " + nombre)
        except IOError:
            dato_invalido("no se pudo guardar la ubicación en el archivo.")
            return False

        TablaHash.insertar(self, clave, nombre)
        print("Ubicación agregada exitosamente.")
        return True

    # Elimina una ubicación (de memoria y del archivo). O(n²)
    def eliminar_ubicacion(self, clave):
        if not isinstance(clave, str):
            return False
        clave = clave.strip().upper()
        if not TablaHash.eliminar(self, clave):
            return False
        self.guardar_datos()
        return True

    # Busca el ID a partir del NOMBRE (sin importar mayúsculas). O(n)
    def buscar_id(self, nombre):
        if not isinstance(nombre, str):
            return None
        buscado = nombre.strip().lower()
        for entrada in self.entradas():
            if entrada[1].lower() == buscado:
                return entrada[0]
        return None

    # Acepta un ID o un NOMBRE y devuelve el ID (o None). O(n)
    def resolver(self, texto):
        if not isinstance(texto, str):
            return None
        limpio = texto.strip()
        if limpio == "":
            return None
        if self.existe(limpio.upper()):
            return limpio.upper()
        return self.buscar_id(limpio)

    # Muestra las ubicaciones ordenadas por ID. O(n²)
    def mostrar(self):
        if self.total == 0:
            print("[Aviso]: La tabla de ubicaciones está vacía.")
            return
        for clave in ordenar_lista(self.claves()):
            print(clave, ":", self.buscar(clave))


# Se crea el objeto compartido por todo el sistema.
ubicaciones = TablaHashUbicaciones()
