# ============================================================
# GESTIÓN DE PAQUETES
# ============================================================
# Cada paquete es una lista de 5 posiciones:
#   [ID, origen, destino, prioridad, estado]      (ver constantes C_*)
# Se guardan en una TablaHash propia (ID -> paquete) y se lleva una lista
# "orden" con los IDs en el orden en que se registraron.
#
# Notación Big-O (n = paquetes registrados):
#   buscar / insertar por ID -> O(1) promedio (tabla hash propia).
#   Cada paquete tiene 5 campos fijos, así que tratarlo cuesta O(1).

from Archivos import agregar_linea, escribir_lineas, leer_lineas
from manejo_de_excepciones import dato_no_encontrado, dato_duplicado, dato_invalido
from tabla_hash import TablaHash, ubicaciones
from grafo import rutas

ARCHIVO = "paquetes.txt"

# posiciones dentro de la lista de un paquete
C_ID = 0
C_ORIGEN = 1
C_DESTINO = 2
C_PRIORIDAD = 3
C_ESTADO = 4

# el índice es el nivel de prioridad (la posición 0 no se usa)
PRIORIDADES = ["", "Estándar", "Exprés", "Urgente"]
ESTADOS = ["Registrado", "En tránsito", "En reparto", "Entregado", "Cancelado"]

paquetes = TablaHash()
orden = []


# ---------- utilidades ----------

def _prioridad_valida(valor):
    """Entero 1, 2 o 3 (rechaza texto, decimales y True/False)."""
    return isinstance(valor, int) and not isinstance(valor, bool) and 1 <= valor <= 3


def _limpiar(texto):
    """Quita espacios sobrantes y cambia '|' por '/' (el '|' separa campos
    en el archivo; así lo que se ve en memoria es igual a lo que se guarda)."""
    return texto.strip().replace("|", "/")


# Qué hace: convierte un paquete en una línea del archivo.
# Complejidad: O(1) -> siempre 5 campos.
def linea_paquete(p):
    partes = []
    for campo in p:
        partes.append(str(campo))
    return "|".join(partes)


# Qué hace: agrega UNA línea al final del archivo. True si se guardó.
# Complejidad: O(1)
def agregar_paquete_archivo(p):
    try:
        agregar_linea(ARCHIVO, linea_paquete(p))
        return True
    except IOError:
        dato_invalido("no se pudo guardar en el archivo.")
        return False


# Qué hace: reescribe el archivo completo con los paquetes en memoria.
# Complejidad: O(n)
def guardar_paquetes():
    lineas = []
    for id_ in orden:
        lineas.append(linea_paquete(paquetes.buscar(id_)))
    try:
        escribir_lineas(ARCHIVO, lineas)
        return True
    except IOError:
        dato_invalido("no se pudo guardar en el archivo; los cambios solo están en memoria.")
        return False


# Qué hace: lee el archivo al iniciar y reconstruye la tabla. Omite líneas
#           incompletas, con prioridad/estado inválidos o con ID repetido.
# Complejidad: O(n)
def cargar_paquetes():
    omitidas = 0
    for linea in leer_lineas(ARCHIVO):
        partes = linea.split("|")
        if (len(partes) != 5 or partes[0].strip() == ""
                or partes[3] not in ["1", "2", "3"]
                or partes[4] not in ESTADOS
                or paquetes.existe(partes[0])):
            omitidas = omitidas + 1
            continue
        p = [partes[0], partes[1], partes[2], int(partes[3]), partes[4]]
        paquetes.insertar(p[C_ID], p)
        orden.append(p[C_ID])
    if omitidas > 0:
        dato_invalido(f"se omitieron {omitidas} línea(s) dañadas de {ARCHIVO}.")


# Qué hace: devuelve un paquete como texto legible.
# Complejidad: O(1)
def texto(p):
    return f"[{p[C_ID]}] {p[C_ORIGEN]} -> {p[C_DESTINO]} | {PRIORIDADES[p[C_PRIORIDAD]]} | {p[C_ESTADO]}"


# ---------- operaciones ----------

# Qué hace: valida, crea el paquete (estado "Registrado"), lo guarda en el
#           archivo y luego en la tabla. Devuelve el ID o None si falló.
# Complejidad: O(1) promedio.
def registrar(id_, origen, destino, prioridad):
    if not isinstance(id_, str) or not isinstance(origen, str) or not isinstance(destino, str):
        dato_invalido("ID, origen y destino deben ser texto.")
        return None
    if not _prioridad_valida(prioridad):
        dato_invalido("la prioridad debe ser 1, 2 o 3.")
        return None

    id_ = _limpiar(id_).upper()
    origen = _limpiar(origen)
    destino = _limpiar(destino)

    if id_ == "":
        dato_invalido("el ID no puede estar vacío.")
        return None
    if paquetes.existe(id_):
        dato_duplicado("Paquete", id_)
        return None
    if origen == "" or destino == "":
        dato_invalido("origen y destino son obligatorios.")
        return None

    p = [id_, origen, destino, prioridad, ESTADOS[0]]
    if not agregar_paquete_archivo(p):
        return None          # si no se pudo guardar, no se registra

    paquetes.insertar(id_, p)
    orden.append(id_)
    print("Registrado:", texto(p))
    return id_


# Qué hace: busca un paquete por ID, lo muestra y lo devuelve (o None).
# Complejidad: O(1) promedio.
def consultar(id_):
    if not isinstance(id_, str):
        dato_invalido("el ID debe ser texto.")
        return None
    id_ = id_.strip().upper()
    p = paquetes.buscar(id_)
    if p is None:
        dato_no_encontrado("Paquete", id_)
        return None
    print(texto(p))
    return p


# Qué hace: muestra todos los paquetes en orden de registro.
# Complejidad: O(n)
def listar():
    if len(orden) == 0:
        print("No hay paquetes registrados.")
        return
    for id_ in orden:
        print(texto(paquetes.buscar(id_)))


# Qué hace: cambia estado, prioridad, origen o destino de un paquete,
#           validando el valor nuevo, y actualiza el archivo. True si cambió.
# Complejidad: O(n) -> guardar_paquetes() reescribe el archivo completo.
def modificar(id_, campo, valor):
    if not isinstance(id_, str) or not isinstance(campo, str):
        dato_invalido("el ID y el campo deben ser texto.")
        return False

    id_ = id_.strip().upper()
    campo = campo.strip().lower()
    p = paquetes.buscar(id_)
    if p is None:
        dato_no_encontrado("Paquete", id_)
        return False

    if campo == "estado":
        if valor not in ESTADOS:
            dato_invalido("valor inválido para estado.")
            return False
        p[C_ESTADO] = valor
    elif campo == "prioridad":
        if not _prioridad_valida(valor):
            dato_invalido("valor inválido para prioridad.")
            return False
        p[C_PRIORIDAD] = valor
    elif campo == "origen" or campo == "destino":
        if not isinstance(valor, str) or _limpiar(valor) == "":
            dato_invalido(f"valor inválido para {campo}.")
            return False
        if campo == "origen":
            p[C_ORIGEN] = _limpiar(valor)
        else:
            p[C_DESTINO] = _limpiar(valor)
    else:
        dato_invalido("campo inválido.")
        return False

    guardar_paquetes()
    print("Actualizado:", texto(p))
    return True


# Qué hace: pide confirmación (s/n) y, si se acepta, borra el paquete y
#           actualiza el archivo. True si se eliminó.
# Complejidad: O(n) -> sacar de "orden" y reescribir el archivo.
def eliminar(id_):
    if not isinstance(id_, str):
        dato_invalido("el ID debe ser texto.")
        return False

    id_ = id_.strip().upper()
    p = paquetes.buscar(id_)
    if p is None:
        dato_no_encontrado("Paquete", id_)
        return False

    try:
        respuesta = input(f"¿Eliminar {texto(p)}? (s/n): ").strip().lower()
    except EOFError:
        print("\nEntrada cancelada; no se eliminó nada.")
        return False

    if respuesta != "s":
        print("Eliminación cancelada.")
        return False

    paquetes.eliminar(id_)
    orden.remove(id_)
    guardar_paquetes()
    print("Paquete eliminado.")
    return True


# Qué hace: busca el paquete, resuelve su origen y destino (por ID o por
#           nombre de ubicación) y muestra la ruta más corta entre ellos.
# Complejidad: paquete O(1); resolver ubicaciones O(V); Dijkstra O(V² + E).
#              Total: O(V² + E).
def consultar_ruta_paquete(id_paquete):
    if not isinstance(id_paquete, str):
        dato_invalido("el ID debe ser texto.")
        return None

    id_paquete = id_paquete.strip().upper()
    p = paquetes.buscar(id_paquete)
    if p is None:
        dato_no_encontrado("Paquete", id_paquete)
        return None

    origen = ubicaciones.resolver(p[C_ORIGEN])
    destino = ubicaciones.resolver(p[C_DESTINO])

    if origen is None:
        dato_invalido(f"el origen '{p[C_ORIGEN]}' no está registrado como ubicación.")
        return None
    if destino is None:
        dato_invalido(f"el destino '{p[C_DESTINO]}' no está registrado como ubicación.")
        return None

    print("\nPaquete:", id_paquete)
    return rutas.ruta_mas_corta(origen, destino)


cargar_paquetes()
