from archivos import escribir, agregar, leer

ARCHIVO = "paquetes.txt"
CAMPOS = ("id", "origen", "destino", "prioridad", "estado")

PRIORIDADES = {1: "Estándar", 2: "Exprés", 3: "Urgente"}
ESTADOS = ["Registrado", "En tránsito", "En reparto", "Entregado", "Cancelado"]
paquetes = {}


def linea_paquete(p):
    return "|".join(str(p[c]).replace("|", "/") for c in CAMPOS) + "\n"

def guardar_paquetes():
    escribir(ARCHIVO, [linea_paquete(p) for p in paquetes.values()])

def cargar_paquetes():
    for linea in leer(ARCHIVO):
        partes = linea.strip().split("|")
        if len(partes) == 5 and partes[3] in ("1", "2", "3"):
            p = dict(zip(CAMPOS, partes))
            p["prioridad"] = int(p["prioridad"])
            paquetes[p["id"]] = p


def texto(p):
    return f"[{p['id']}] {p['origen']} -> {p['destino']} | {PRIORIDADES[p['prioridad']]} | {p['estado']}"

def registrar(id_, origen, destino, prioridad):
    id_ = id_.strip().upper()
    if not id_ or id_ in paquetes:
        print("Error: el ID está vacío o ya existe.")
    elif not origen.strip() or not destino.strip():
        print("Error: origen y destino son obligatorios.")
    elif prioridad not in PRIORIDADES:
        print("Error: la prioridad debe ser 1, 2 o 3.")
    else:
        paquetes[id_] = {"id": id_, "origen": origen.strip(), "destino": destino.strip(),
                         "prioridad": prioridad, "estado": "Registrado"}
        agregar(ARCHIVO, linea_paquete(paquetes[id_]))
        print("Registrado:", texto(paquetes[id_]))
        return id_

def consultar(id_):
    p = paquetes.get(id_.strip().upper())
    print(texto(p) if p else "No se encontró ese paquete.")
    return p

def listar():
    if not paquetes:
        print("No hay paquetes registrados.")
    for p in paquetes.values():
        print(texto(p))

def modificar(id_, campo, valor):
    p = paquetes.get(id_.strip().upper())
    if not p:
        print("No se encontró ese paquete.")
    elif campo not in ("estado", "prioridad", "origen", "destino"):
        print("Campo inválido.")
    elif (campo == "estado" and valor not in ESTADOS) or \
         (campo == "prioridad" and valor not in PRIORIDADES) or \
         (campo in ("origen", "destino") and not valor.strip()):
        print("Valor inválido para", campo)
    else:
        p[campo] = valor.strip() if isinstance(valor, str) else valor
        guardar_paquetes()
        print("Actualizado:", texto(p))

def eliminar(id_):
    id_ = id_.strip().upper()
    p = paquetes.get(id_)
    if not p:
        print("No se encontró ese paquete.")
    elif input(f"¿Eliminar {texto(p)}? (s/n): ").strip().lower() == "s":
        del paquetes[id_]
        guardar_paquetes()
        print("Paquete eliminado.")
    else:
        print("Eliminación cancelada.")

def consultar_ruta_paquete(id_paquete):
    paquete = paquetes.get(id_paquete.strip().upper())

    if not paquete:
        print("Paquete no encontrado.")
        return

    origen = ubicaciones.buscar_id(paquete["origen"])
    destino = ubicaciones.buscar_id(paquete["destino"])

    if origen is None or destino is None:
        print("El origen o destino no está registrado.")
        return

    print("\nPaquete:", id_paquete.upper())
    rutas.ruta_mas_corta(origen, destino)


cargar_paquetes()

