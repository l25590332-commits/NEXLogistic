

from Archivos import leer_lineas, escribir_lineas, agregar_linea
from manejo_de_excepciones import dato_duplicado, dato_invalido

#Define el archivo que se usa para guardar las ubicaciones.
ARCHIVO_UBICACIONES = "ubicaciones.txt"


# Ordena una lista de textos (insertion sort). Complejidad: O(n²).
def ordenar_lista(lista):
    #Recorre la lista desde el inicio hasta al final
    for i in range(1, len(lista)):
        #Guarda el valor del actual que vamos a acomodar.
        actual = lista[i]
        j = i - 1
        # Inicia un índice 'j' justo una posición a la izquierda
        while j >= 0 and lista[j] > actual:
            lista[j + 1] = lista[j]
            j = j - 1
        lista[j + 1] = actual
    return lista


class TablaHash:
    """Tabla hash genérica con encadenamiento (listas de listas)."""
# Método constructor: se ejecuta al crear una nueva TablaHash.
    def __init__(self, tamano=17):
        # Guarda la capacidad actual de cubetas de la tabla.
        self.tamano = tamano
        self.total = 0
        self.cubetas = []
        for i in range(tamano):
            self.cubetas.append([])

    # Función hash. Complejidad: O(L), L = largo de la clave (constante).
    def _indice(self, clave):
        suma = 0
        # Convierte la clave a texto
        for caracter in str(clave):
            suma = (suma * 31 + ord(caracter)) % self.tamano
            # Devuelve el número de cubeta asignado a esa clave.
        return suma

    # Método que busca y devuelve el par completo
    def _entrada(self, clave):
        for entrada in self.cubetas[self._indice(clave)]:
            if entrada[0] == clave:
                return entrada
        return None

    # Duplica el tamaño y recoloca todas las entradas. O(n).
    def _redimensionar(self):
        # Guarda una referencia temporal a las cubetas
        viejas = self.cubetas
        # Duplica el tamaño de la tabla y suma 1
        self.tamano = self.tamano * 2 + 1
        self.cubetas = []
        # Crea las nuevas cubetas vacías con el nuevo tamaño
        for i in range(self.tamano):
            self.cubetas.append([])
        for cubeta in viejas:
            for entrada in cubeta:
                self.cubetas[self._indice(entrada[0])].append(entrada)

    # Inserta. Devuelve True si fue nueva, False si la clave ya existía.
    def insertar(self, clave, valor):
        if self._entrada(clave) is not None:
            return False
        # Calcula la cubeta correspondiente y agrega al final el nuevo par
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
    
#Metodo para revisar si la clave esta registrada
    def existe(self, clave):
        return self._entrada(clave) is not None

    # Elimina por medio de la clave
    def eliminar(self, clave):
        #Obtiene la cubeta en donde deveria estar ubicada la clave
        cubeta = self.cubetas[self._indice(clave)]
        for i in range(len(cubeta)):
            if cubeta[i][0] == clave:
                #Elimina ese elemento
                cubeta.pop(i)
                #Resta 1 al contador
                self.total = self.total - 1
                # Devuelve True indicando que sí se encontró
                return True
            # Si terminó el ciclo sin encontrarla, devuelve False.
        return False

    ## Método que extrae y devuelve una lista plana con todos los pares O(n + m).
    def entradas(self):
        #Crea la lista
        lista = []
        #Recorre cada cubeta 
        for cubeta in self.cubetas:
            for entrada in cubeta:
                lista.append(entrada)
        return lista

    # Lista de claves (orden interno). O(n + m).
    def claves(self):
        #Crea la lista.
        lista = []
        for entrada in self.entradas():
            #Agrega solo la posición 0
            #Agrega el par a la lista
            lista.append(entrada[0])
            #Devuelve la lista de claves
        return lista


class TablaHashUbicaciones(TablaHash):
    """Ubicaciones del sistema: ID -> nombre. Se guarda en ubicaciones.txt
    con una línea por ubicación:  ID : Nombre"""

#CReación del constructor.
    def __init__(self):
        TablaHash.__init__(self)
        #Carga los datos del archivo.
        self.cargar_datos()

    # Lee el archivo al iniciar. Ignora líneas mal formadas. O(n)
    def cargar_datos(self):
        # Itera sobre cada línea obtenida del archivo de ubicaciones.
        for linea in leer_lineas(ARCHIVO_UBICACIONES):
            # Verifica que la línea tenga el separador
            if " : " in linea:
                # Divide la línea en dos partes
                partes = linea.split(" : ", 1)
                # Limpia espacios sobrantes del ID
                clave = partes[0].strip().upper()
                nombre = partes[1].strip()
                if clave != "" and nombre != "":
                    # Inserta el registro directamente
                    TablaHash.insertar(self, clave, nombre)

    # Reescribe el archivo completo con las ubicaciones actuales. O(n²)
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

    # Registra una ubicación nueva. Devuelve True si se registró. O(1).
    def insertar(self, clave, nombre):
        #Valida que ambos datos sean solo en texto
        if not isinstance(clave, str) or not isinstance(nombre, str):
            dato_invalido("el ID y el nombre de la ubicación deben ser texto.")
            return False
#Coloca todo en mayusculas y sin espacios.
        clave = clave.strip().upper()
        nombre = nombre.strip()
#Valida que si haya datos dentro de los registros.
        if clave == "" or nombre == "":
            dato_invalido("el ID y el nombre de la ubicación no pueden estar vacíos.")
            return False

        # estos símbolos romperían el formato de los archivos
        if " " in clave or ":" in clave or "|" in clave:
            dato_invalido("el ID no puede contener espacios, ':' ni '|'.")
            return False
#Revisa que no haya datos duplicados
        if self.existe(clave):
            dato_duplicado("Ubicación", clave)
            return False

        # Primero se guarda en el archivo; si falla, la memoria no cambia.
        try:
            agregar_linea(ARCHIVO_UBICACIONES, clave + " : " + nombre)
        except IOError:
            dato_invalido("no se pudo guardar la ubicación en el archivo.")
            return False
#En caso de que todo este correcto guarda la clave.
        TablaHash.insertar(self, clave, nombre)
        print("Ubicación agregada exitosamente.")
        return True

    # Elimina una ubicación O(n²)
    def eliminar_ubicacion(self, clave):
        #Revisa que solo sea texto.
        if not isinstance(clave, str):
            return False
        # Generaliza el ID para que sea má fácil de encontrar
        clave = clave.strip().upper()
        #Elimina con la función de eliminar.
        if not TablaHash.eliminar(self, clave):
            return False
        self.guardar_datos()
        return True

    # Busca el ID a partir del NOMBRE O(n)
    def buscar_id(self, nombre):
        #Revisa que la opción solo sea texto
        if not isinstance(nombre, str):
            return None
        buscado = nombre.strip().lower()
        for entrada in self.entradas():
            if entrada[1].lower() == buscado:
                return entrada[0]
        return None

    # Método que acepta indistintamente un ID o un Nombre y siempre devuelve el ID oficial.
    def resolver(self, texto):
        #Revisa que solo sea texto
        if not isinstance(texto, str):
            return None
        #Limpia los espacios.
        limpio = texto.strip()
        if limpio == "":
            return None
        #Busca por medio del id
        if self.existe(limpio.upper()):
            return limpio.upper()
        return self.buscar_id(limpio)

    # imprime las ubicaciones de la tabla.
    def mostrar(self):
        if self.total == 0:
            #Opción si la tabla esta vacia.
            print("[Aviso]: La tabla de ubicaciones está vacía.")
            return
        #Ordena las listas por medio de la clave.
        for clave in ordenar_lista(self.claves()):
            print(clave, ":", self.buscar(clave))


# Se crea el objeto compartido por todo el sistema.
ubicaciones = TablaHashUbicaciones()
