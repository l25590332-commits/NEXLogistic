# =====================================================
# PROYECTO: NEXLOGISTICS
# ENCARGADO:MONSE
# MODULO: COLA DE PRIORIDAD
# ALGORITMO: BUBBLE SORT
# NOTACIÓN: BIG-O
# =====================================================
# La cola guarda IDs de paquetes en una lista. El paquete con prioridad
# más alta (3 = Urgente) va primero; con la misma prioridad se respeta el
# orden de llegada (el bubble sort es estable).

from paquetes import paquetes, PRIORIDADES, C_ID, C_ORIGEN, C_DESTINO, C_PRIORIDAD
from manejo_de_excepciones import dato_no_encontrado, dato_duplicado, dato_invalido


# FASE 1. CLASE COLA DE PRIORIDAD
class ColaPrioridad:
    """Administra paquetes por prioridad (n = paquetes en la cola)."""

    def __init__(self):
        """Inicializa la cola. Notación: O(1)."""
        self.elementos = []

    # Quita de la cola los paquetes que ya fueron eliminados del sistema.
    # Notación: O(n).
    def _depurar(self):
        for i in range(len(self.elementos) - 1, -1, -1):
            if not paquetes.existe(self.elementos[i]):
                self.elementos.pop(i)

    # FASE 2. INSERTAR PAQUETE
    def encolar(self, id_paquete):
        """Agrega un paquete. Notación: O(n²) en el peor caso (ordenar)."""
        if not isinstance(id_paquete, str):
            dato_invalido("el ID debe ser texto.")
            return False

        id_paquete = id_paquete.strip().upper()
        self._depurar()

        if not paquetes.existe(id_paquete):
            dato_no_encontrado("Paquete", id_paquete)
            return False

        for elemento in self.elementos:
            if elemento == id_paquete:
                dato_duplicado("Paquete en la cola", id_paquete)
                return False

        self.elementos.append(id_paquete)
        self.ordenar()
        print("Paquete agregado:", id_paquete)
        return True

    # FASE 3. ORDENAMIENTO BUBBLE SORT
    def ordenar(self):
        """Ordena de mayor a menor prioridad.
        Notación: O(n²) peor caso; O(n) si ya está ordenada (la bandera
        'cambio' detiene el proceso cuando una pasada no intercambia nada)."""
        cantidad = len(self.elementos)

        for i in range(cantidad - 1):
            cambio = False
            for j in range(cantidad - 1 - i):
                prioridad_1 = paquetes.buscar(self.elementos[j])[C_PRIORIDAD]
                prioridad_2 = paquetes.buscar(self.elementos[j + 1])[C_PRIORIDAD]

                # el número mayor tiene mayor prioridad
                if prioridad_1 < prioridad_2:
                    auxiliar = self.elementos[j]
                    self.elementos[j] = self.elementos[j + 1]
                    self.elementos[j + 1] = auxiliar
                    cambio = True

            if not cambio:
                break

    # FASE 4. CONSULTAR SIGUIENTE PAQUETE
    def ver_siguiente(self):
        """Consulta el siguiente paquete. Notación: O(n) (re-ordena por si
        se cambió alguna prioridad con 'modificar')."""
        self._depurar()
        self.ordenar()

        if len(self.elementos) == 0:
            dato_invalido("La cola está vacía.")
            return None

        paquete = paquetes.buscar(self.elementos[0])
        print("Siguiente paquete:", paquete[C_ID])
        print("Prioridad:", PRIORIDADES[paquete[C_PRIORIDAD]])
        return paquete

    # FASE 5. ATENDER PAQUETE
    def desencolar(self):
        """Retira el siguiente paquete. Notación: O(n)."""
        self._depurar()
        self.ordenar()

        if len(self.elementos) == 0:
            dato_invalido("No hay paquetes pendientes.")
            return None

        id_paquete = self.elementos.pop(0)
        print("Paquete atendido:", id_paquete)
        return paquetes.buscar(id_paquete)

    # FASE 6. MOSTRAR TODOS LOS PAQUETES
    def mostrar_cola(self):
        """Muestra los paquetes en orden de atención. Notación: O(n)."""
        self._depurar()
        self.ordenar()

        if len(self.elementos) == 0:
            dato_invalido("No hay paquetes en la cola.")
            return

        print("\n===== COLA DE PRIORIDAD =====")
        posicion = 1
        for id_paquete in self.elementos:
            p = paquetes.buscar(id_paquete)
            print(posicion, ".", p[C_ID], "|", p[C_ORIGEN], "->", p[C_DESTINO],
                  "|", PRIORIDADES[p[C_PRIORIDAD]])
            posicion = posicion + 1

    # FASE 7. CONSULTAR TAMAÑO
    def cantidad(self):
        """Devuelve la cantidad de paquetes. Notación: O(1)."""
        return len(self.elementos)
