from Archivos import agregar_with
from manejo_de_excepciones import dato_no_encontrado, dato_duplicado, dato_invalido
from grafo import ubicaciones, rutas

# NOTACIÓN BIG O USADA EN LOS COMENTARIOS
#   n = cantidad de paquetes registrados.
#   El diccionario "paquetes" es una tabla hash: buscar, insertar y borrar
#   por llave (el ID) cuesta O(1) en promedio.
#   Los datos de un paquete son 5 campos fijos, así que tratarlos cuesta O(1).

ARCHIVO = "paquetes.txt"
CAMPOS = ("id", "origen", "destino", "prioridad", "estado")

PRIORIDADES = {1: "Estándar", 2: "Exprés", 3: "Urgente"}
ESTADOS = ["Registrado", "En tránsito", "En reparto", "Entregado", "Cancelado"]
paquetes = {}


# Qué hace: convierte un paquete en una línea de texto para el archivo
#           (ID|origen|destino|prioridad|estado).
# Complejidad: O(1) -> siempre une los mismos 5 campos, sin importar n.
def linea_paquete(p):
    return "|".join(str(p[c]).replace("|", "/") for c in CAMPOS) + "\n"

# Qué hace: agrega UNA línea al final del archivo (modo 'a', con agregar_with de
#           la librería Archivos). Devuelve True si se guardó y False si falló.
# Complejidad: O(1) -> escribe una sola línea, no recorre los demás paquetes.
def agregar_paquete_archivo(p):
    try:
        agregar_with(ARCHIVO, [linea_paquete(p)])
        return True
    except IOError:
        dato_invalido("no se pudo guardar en el archivo.")
        return False

# Qué hace: reescribe el archivo completo (modo 'w') con todos los paquetes
#           que hay en memoria.
# Complejidad: O(n) -> escribe una línea por cada paquete.
def guardar_paquetes():
    try:
        with open(ARCHIVO, 'w') as archivo:
            archivo.writelines(linea_paquete(p) for p in paquetes.values())
    except IOError:
        dato_invalido("no se pudo guardar en el archivo; los cambios solo están en memoria.")

# Qué hace: lee el archivo al iniciar el programa y reconstruye el diccionario
#           "paquetes". Salta las líneas incompletas o con prioridad inválida.
# Complejidad: O(n) -> lee n líneas y cada inserción al diccionario es O(1).
def cargar_paquetes():
    try:
        with open(ARCHIVO, 'r') as archivo:
            while True:
                linea = archivo.readline()
                if not linea:
                    break
                partes = linea.strip().split("|")
                if len(partes) == 5 and partes[3] in ("1", "2", "3"):
                    p = dict(zip(CAMPOS, partes))
                    p["prioridad"] = int(p["prioridad"])
                    paquetes[p["id"]] = p
    except FileNotFoundError:
        pass  # primera vez: todavía no hay archivo de paquetes
    except (IOError, UnicodeDecodeError):
        dato_invalido("el archivo de paquetes está dañado o no se pudo leer.")


# Qué hace: devuelve un paquete como texto legible para mostrarlo en pantalla.
# Complejidad: O(1) -> arma un texto con los datos de un solo paquete.
def texto(p):
    return f"[{p['id']}] {p['origen']} -> {p['destino']} | {PRIORIDADES[p['prioridad']]} | {p['estado']}"

# Qué hace: valida los datos, crea el paquete (estado "Registrado"), lo guarda
#           en el diccionario y agrega su línea al archivo.
# Complejidad: O(1) -> revisar si el ID existe (id_ in paquetes), insertar en el
#              diccionario y agregar una línea al archivo son O(1) cada uno.
def registrar(id_, origen, destino, prioridad):
    try:
        id_ = id_.strip().upper()
        if not id_:
            dato_invalido("el ID no puede estar vacío.")
        elif id_ in paquetes:
            dato_duplicado("Paquete", id_)
        elif not origen.strip() or not destino.strip():
            dato_invalido("origen y destino son obligatorios.")
        elif prioridad not in PRIORIDADES:
            dato_invalido("la prioridad debe ser 1, 2 o 3.")
        else:
            paquetes[id_] = {"id": id_, "origen": origen.strip(), "destino": destino.strip(),
                             "prioridad": prioridad, "estado": "Registrado"}
            if not agregar_paquete_archivo(paquetes[id_]):
                del paquetes[id_]  # si no se pudo guardar, no se registra
                return
            print("Registrado:", texto(paquetes[id_]))
            return id_
    except (AttributeError, TypeError):
        dato_invalido("ID, origen y destino deben ser texto y la prioridad un número.")

# Qué hace: busca un paquete por su ID, lo muestra y lo devuelve (o None si
#           no existe).
# Complejidad: O(1) -> paquetes.get(id_) busca directo por llave en la tabla hash.
def consultar(id_):
    try:
        id_ = id_.strip().upper()
    except AttributeError:
        dato_invalido("el ID debe ser texto.")
        return None
    p = paquetes.get(id_)
    if p:
        print(texto(p))
    else:
        dato_no_encontrado("Paquete", id_)
    return p

# Qué hace: muestra todos los paquetes registrados.
# Complejidad: O(n) -> recorre y muestra cada uno de los n paquetes.
def listar():
    if not paquetes:
        print("No hay paquetes registrados.")
    for p in paquetes.values():
        print(texto(p))

# Qué hace: cambia un campo (estado, prioridad, origen o destino) de un paquete
#           existente, validando el valor nuevo, y actualiza el archivo.
# Complejidad: O(n) -> buscar y cambiar el dato es O(1), pero guardar_paquetes()
#              reescribe el archivo completo, y eso domina el costo.
def modificar(id_, campo, valor):
    try:
        id_ = id_.strip().upper()
        p = paquetes.get(id_)
        if not p:
            dato_no_encontrado("Paquete", id_)
        elif campo not in ("estado", "prioridad", "origen", "destino"):
            dato_invalido("campo inválido.")
        elif (campo == "estado" and valor not in ESTADOS) or \
             (campo == "prioridad" and valor not in PRIORIDADES) or \
             (campo in ("origen", "destino") and not valor.strip()):
            dato_invalido(f"valor inválido para {campo}.")
        else:
            p[campo] = valor.strip() if isinstance(valor, str) else valor
            guardar_paquetes()
            print("Actualizado:", texto(p))
    except (AttributeError, TypeError):
        dato_invalido("el ID y el valor tienen un tipo de dato inválido.")

# Qué hace: pide confirmación (s/n) y, si se acepta, borra el paquete del
#           diccionario y actualiza el archivo.
# Complejidad: O(n) -> borrar del diccionario (del) es O(1), pero
#              guardar_paquetes() reescribe el archivo completo.
def eliminar(id_):
    try:
        id_ = id_.strip().upper()
        p = paquetes.get(id_)
        if not p:
            dato_no_encontrado("Paquete", id_)
        elif input(f"¿Eliminar {texto(p)}? (s/n): ").strip().lower() == "s":
            del paquetes[id_]
            guardar_paquetes()
            print("Paquete eliminado.")
        else:
            print("Eliminación cancelada.")
    except AttributeError:
        dato_invalido("el ID debe ser texto.")
    except EOFError:
        print("\nEntrada cancelada; no se eliminó nada.")

# Qué hace: busca el paquete, obtiene su origen y destino en las ubicaciones y
#           muestra la ruta más corta entre ellos.
# Complejidad: encontrar el paquete es O(1); ubicaciones.buscar_id recorre las
#              ubicaciones: O(V); y rutas.ruta_mas_corta (Dijkstra de GrafoRutas)
#              repite V veces un recorrido de V ubicaciones donde revisa la lista
#              "visitados" (O(V)), lo que da O(V^3), con V = ubicaciones del grafo.
#              Total: O(V^3).
def consultar_ruta_paquete(id_paquete):
    id_paquete = id_paquete.strip().upper()
    paquete = paquetes.get(id_paquete)

    if not paquete:
        dato_no_encontrado("Paquete", id_paquete)
        return

    origen = ubicaciones.buscar_id(paquete["origen"])
    destino = ubicaciones.buscar_id(paquete["destino"])

    if origen is None or destino is None:
        dato_invalido("el origen o destino no está registrado.")
        return

    print("\nPaquete:", id_paquete)
    rutas.ruta_mas_corta(origen, destino)


cargar_paquetes()