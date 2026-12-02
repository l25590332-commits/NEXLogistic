
import heapq

class ColaPrioridad:

    def __init__(self, paquetes):
        self.heap = []
        self.paquetes = paquetes
        self.contador = 0
        self.registrados = set()

    # Agregar un paquete a la cola
    def encolar(self, id_paquete):

        if id_paquete not in self.paquetes:
            print("Error: el paquete no existe.")
            return

        if id_paquete in self.registrados:
            print("El paquete ya está en la cola.")
            return

        paquete = self.paquetes[id_paquete]

        prioridad = paquete["prioridad"]

        # Se utiliza el negativo para dar prioridad
        # al número más grande
        heapq.heappush(
            self.heap,
            (-prioridad, self.contador, id_paquete)
        )

        self.contador += 1
        self.registrados.add(id_paquete)

        print("Paquete agregado a la cola:", id_paquete)

    # Consultar el siguiente paquete
    def ver_siguiente(self):

        if not self.heap:
            print("La cola está vacía.")
            return None

        id_paquete = self.heap[0][2]

        return self.paquetes[id_paquete]

    # Atender el paquete de mayor prioridad
    def desencolar(self):

        if not self.heap:
            print("No hay paquetes pendientes.")
            return None

        prioridad, orden, id_paquete = heapq.heappop(
            self.heap
        )

        self.registrados.remove(id_paquete)

        paquete = self.paquetes[id_paquete]

        print("Paquete seleccionado:", id_paquete)
        print("Tipo de envío:",
              {1: "Estándar", 2: "Exprés", 3: "Urgente"}[paquete["prioridad"]])

        return paquete

    # Mostrar todos los paquetes pendientes
    def mostrar_cola(self):

        if not self.heap:
            print("La cola está vacía.")
            return

        temporal = sorted(self.heap)

        print("\n--- COLA DE PRIORIDAD ---")

        for prioridad, orden, id_paquete in temporal:

            paquete = self.paquetes[id_paquete]

            tipo = {1: "Estándar", 2: "Exprés", 3: "Urgente"}[
                paquete["prioridad"]
            ]

            print(id_paquete, "-", tipo)

    # Consultar cantidad de paquetes
    def cantidad(self):
        return len(self.heap)
