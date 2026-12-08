# =====================================================
# PROYECTO: NEXLOGISTICS
# MODULO: COLA DE PRIORIDAD
# RESPONSABLE: MONSE
# ALGORITMO: BUBBLE SORT
# NOTACIÓN: BIG-O
# =====================================================

# Importamos el diccionario de paquetes y prioridades
from paquetes import paquetes, PRIORIDADES

# Importamos la librería de excepciones
import manejo_de_excepciones

# FASE 1. CLASE COLA DE PRIORIDAD
class ColaPrioridad:
    """Administra paquetes por prioridad. Notación: O(n²)."""

    # Inicializamos la cola
    def __init__(self):
        """Inicializa la cola. Notación: O(1)."""
        self.elementos = []

    # FASE 2. INSERTAR PAQUETE
    def encolar(self, id_paquete):
        """Agrega un paquete. Notación: O(n²)."""

        # Verificamos que el paquete exista
        if id_paquete not in paquetes:
            manejo_de_excepciones.dato_no_encontrado("Paquete", id_paquete)
            return

        # Evitamos agregar dos veces el mismo paquete
        for elemento in self.elementos:
            if elemento == id_paquete:
                manejo_de_excepciones.dato_duplicado("Paquete en la cola", id_paquete)
                return

        # Agregamos el identificador
        self.elementos.append(id_paquete)

        # Organizamos las prioridades
        self.ordenar()

        print("Paquete agregado:", id_paquete)

    # FASE 3. ORDENAMIENTO BUBBLE SORT
    def ordenar(self):
        """Ordena por prioridad. Notación: O(n²)."""

        cantidad = len(self.elementos)

        # Recorremos los elementos de la cola
        for i in range(cantidad - 1):

            for j in range(cantidad - 1 - i):

                # Obtenemos las prioridades
                prioridad_1 = paquetes[self.elementos[j]]["prioridad"]
                prioridad_2 = paquetes[self.elementos[j + 1]]["prioridad"]

                # El número mayor tiene mayor prioridad
                if prioridad_1 < prioridad_2:

                    # Intercambiamos los paquetes
                    auxiliar = self.elementos[j]
                    self.elementos[j] = self.elementos[j + 1]
                    self.elementos[j + 1] = auxiliar

    # FASE 4. CONSULTAR SIGUIENTE PAQUETE
    def ver_siguiente(self):
        """Consulta el siguiente paquete. Notación: O(n²)."""

        self.ordenar()

        if len(self.elementos) == 0:
            manejo_de_excepciones.dato_invalido("La cola está vacía.")
            return None

        id_paquete = self.elementos[0]

        print("Siguiente paquete:", id_paquete)
        print("Prioridad:",
              PRIORIDADES[paquetes[id_paquete]["prioridad"]])

        return paquetes[id_paquete]

    # FASE 5. ATENDER PAQUETE
    def desencolar(self):
        """Retira el siguiente paquete. Notación: O(n²)."""

        self.ordenar()

        if len(self.elementos) == 0:
            manejo_de_excepciones.dato_invalido("No hay paquetes pendientes.")
            return None

        # Retiramos el primer elemento
        id_paquete = self.elementos.pop(0)

        print("Paquete atendido:", id_paquete)

        return paquetes[id_paquete]

    # FASE 6. MOSTRAR TODOS LOS PAQUETES
    def mostrar_cola(self):
        """Muestra los paquetes. Notación: O(n²)."""

        self.ordenar()

        if len(self.elementos) == 0:
            manejo_de_excepciones.dato_invalido("No hay paquetes en la cola.")
            return

        print("\n===== COLA DE PRIORIDAD =====")

        for id_paquete in self.elementos:
            p = paquetes[id_paquete]

            print(
                p["id"], "|",
                p["origen"], "->",
                p["destino"], "|",
                PRIORIDADES[p["prioridad"]]
            )

        
    # FASE 7. CONSULTAR TAMAÑO
    def cantidad(self):
        """Devuelve la cantidad de paquetes. Notación: O(1)."""

        return len(self.elementos)
    