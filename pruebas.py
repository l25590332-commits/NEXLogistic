# Arnés de pruebas de NexLogistics.
# Cada caso se ejecuta en un proceso NUEVO y en una carpeta temporal vacía
# (así no se contaminan los archivos .txt entre casos). El estado PASS/FAIL
# se decide comparando la salida real contra los textos esperados.
#
# Uso:  python3 pruebas.py [carpeta_del_codigo] [carpeta_temporal]

import os
import subprocess
import sys
import tempfile

CODIGO = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
TEMPORAL = sys.argv[2] if len(sys.argv) > 2 else None
os.environ["PYTHONPATH"] = CODIGO
os.environ["PYTHONIOENCODING"] = "utf-8"

SETUP = '''
from grafo import rutas
rutas.agregar_ubicacion("A", "Almacen")
rutas.agregar_ubicacion("B", "Bodega")
rutas.agregar_ubicacion("C", "Centro")
rutas.agregar_ubicacion("D", "Destino")
rutas.agregar_ubicacion("E", "Extra")
'''

# Cada caso: [id, módulo, tipo, caso, entrada, esperado, fases, textos_esperados, textos_prohibidos]
# fase = [codigo_python | "MAIN", texto_para_stdin]
# texto esperado = "texto"  o  ["texto", veces_minimas]
CASOS = []


def caso(id_, modulo, tipo, nombre, entrada, esperado, fases, esperados, prohibidos=None):
    if prohibidos is None:
        prohibidos = []
    CASOS.append([id_, modulo, tipo, nombre, entrada, esperado, fases, esperados, prohibidos + ["Traceback"]])


caso("TC-01", "paquetes", "Flujo normal",
     "Registrar, consultar y listar un paquete",
     "registrar('p1','Almacen','Bodega',3); consultar('p1'); listar()",
     "Se registra como P1 (ID en mayúsculas); consultar y listar lo muestran; 1 paquete",
     [["""
from paquetes import registrar, consultar, listar, paquetes, orden
registrar("p1", "Almacen", "Bodega", 3)
consultar("p1")
listar()
print("TOTAL=", paquetes.total, "ORDEN=", orden)
""", ""]],
     ["Registrado: [P1] Almacen -> Bodega | Urgente | Registrado",
      ["[P1] Almacen -> Bodega | Urgente | Registrado", 3],
      "TOTAL= 1 ORDEN= ['P1']"])

caso("TC-02", "paquetes / grafo / cola", "Límite: vacío",
     "ID vacío, origen en blanco, listas vacías y ubicación vacía",
     "registrar('', ..); registrar('P1','  ','B',1); listar() sin datos; desencolar() sin datos; agregar_ubicacion('', 'X')",
     "Cada operación muestra su error; ninguna lanza excepción",
     [["""
from paquetes import registrar, listar
from cola_prioridad import ColaPrioridad
from grafo import rutas
registrar("", "A", "B", 1)
registrar("   ", "A", "B", 1)
registrar("P1", "   ", "B", 1)
listar()
c = ColaPrioridad()
c.desencolar()
c.ver_siguiente()
c.mostrar_cola()
rutas.agregar_ubicacion("", "X")
rutas.agregar_ubicacion("X", "   ")
rutas.mostrar_rutas()
""", ""]],
     [["Error: el ID no puede estar vacío.", 2],
      "Error: origen y destino son obligatorios.",
      "No hay paquetes registrados.",
      "Error: No hay paquetes pendientes.",
      "Error: La cola está vacía.",
      "Error: No hay paquetes en la cola.",
      ["Error: el ID y el nombre de la ubicación no pueden estar vacíos.", 2],
      "No hay ubicaciones registradas."])

caso("TC-03", "paquetes / grafo / cola", "Límite: duplicados",
     "Paquete, ubicación, ruta (también en sentido inverso) y cola duplicados",
     "registrar P1 tres veces (p1, P1, ' p1 '); agregar_ubicacion('a'); agregar_ruta A-B y B-A; encolar p1 y P1",
     "Cada duplicado se rechaza con su mensaje; solo queda 1 paquete",
     [[SETUP + """
from paquetes import registrar, paquetes
from cola_prioridad import ColaPrioridad
registrar("p1", "A", "B", 1)
registrar("P1", "A", "B", 2)
registrar(" p1 ", "C", "D", 3)
rutas.agregar_ubicacion("a", "Otro")
rutas.agregar_ruta("A", "B", 3)
rutas.agregar_ruta("B", "A", 9)
c = ColaPrioridad()
c.encolar("p1")
c.encolar("P1")
print("TOTAL=", paquetes.total, "COLA=", c.cantidad())
""", ""]],
     [["Error: Paquete 'P1' ya existe.", 2],
      "Error: Ubicación 'A' ya existe.",
      "Error: Ruta 'B - A' ya existe.",
      "Error: Paquete en la cola 'P1' ya existe.",
      "TOTAL= 1 COLA= 1"])

caso("TC-04", "paquetes / grafo / cola", "Límite: inexistentes",
     "Operaciones sobre paquetes, ubicaciones y rutas que no existen",
     "consultar/eliminar/modificar('zz'); agregar_ruta('A','X'); eliminar_ruta A-B sin ruta; consultar_rutas('X'); Dijkstra hacia 'X'; eliminar_ubicacion('X'); encolar('zz')",
     "Todas devuelven 'no encontrado' sin excepción",
     [[SETUP + """
from paquetes import consultar, eliminar, modificar, consultar_ruta_paquete
from cola_prioridad import ColaPrioridad
consultar("zz")
eliminar("zz")
modificar("zz", "estado", "Entregado")
consultar_ruta_paquete("zz")
rutas.agregar_ruta("A", "X", 3)
rutas.agregar_ruta("X", "A", 3)
rutas.eliminar_ruta("A", "B")
rutas.consultar_rutas("X")
rutas.ruta_mas_corta("A", "X")
rutas.eliminar_ubicacion("X")
ColaPrioridad().encolar("zz")
""", ""]],
     [["Error: Paquete 'ZZ' no encontrado.", 5],
      ["Error: Ubicación 'X' no encontrado.", 5],
      "Error: Ruta 'A - B' no encontrado."])

caso("TC-05", "paquetes / grafo", "Entradas inválidas (funciones)",
     "Prioridad 9, '2', True; ID None/número; campo y estado inválidos; distancia 0, -5, 'abc', nan; ruta de A a A",
     "registrar(..., 9 / '2' / True); registrar(None..); modificar(campo raro / estado 'Volando' / prioridad 0 / origen '  '); agregar_ruta(peso 0, -5, 'abc', nan); agregar_ruta('A','A',3)",
     "Cada entrada inválida se rechaza con su mensaje y el paquete válido 'ok' se registra",
     [[SETUP + """
from paquetes import registrar, modificar
registrar("p1", "A", "B", 9)
registrar("p1", "A", "B", "2")
registrar("p1", "A", "B", True)
registrar(None, "A", "B", 1)
registrar(123, "A", "B", 1)
registrar("ok", "A", "B", 1)
modificar("ok", "campo_raro", "x")
modificar("ok", "estado", "Volando")
modificar("ok", "prioridad", 0)
modificar("ok", "origen", "   ")
rutas.agregar_ruta("A", "B", 0)
rutas.agregar_ruta("A", "B", -5)
rutas.agregar_ruta("A", "B", "abc")
rutas.agregar_ruta("A", "B", float("nan"))
rutas.agregar_ruta("A", "A", 3)
""", ""]],
     [["Error: la prioridad debe ser 1, 2 o 3.", 3],
      ["Error: ID, origen y destino deben ser texto.", 2],
      "Registrado: [OK]",
      "Error: campo inválido.",
      "Error: valor inválido para estado.",
      "Error: valor inválido para prioridad.",
      "Error: valor inválido para origen.",
      ["Error: la distancia debe ser un número mayor que cero.", 4],
      "Error: una ruta necesita dos ubicaciones distintas."],
     ["Ruta agregada"])

caso("TC-06", "manejo_de_excepciones", "Entradas inválidas (teclado)",
     "Opción con texto / fuera de rango; decimal con texto, 0, negativo, nan e inf",
     "stdin: abc, 9, -1, 2  y  abc, 0, -3, nan, inf, 4.5",
     "Repite la pregunta hasta recibir un valor válido: opción 2 y decimal 4.5",
     [["""
from manejo_de_excepciones import solicitar_opcion, solicitar_decimal
print("OPCION=", solicitar_opcion("op: ", 0, 5))
print("DECIMAL=", solicitar_decimal("km: "))
""", "abc\n9\n-1\n2\nabc\n0\n-3\nnan\ninf\n4.5\n"]],
     [["Error: Debes introducir un número entero.", 1],
      ["Error: Selecciona una opción entre 0 y 5.", 2],
      "OPCION= 2",
      ["Error: Debes introducir un número válido.", 3],
      ["Error: El valor debe ser mayor que cero.", 2],
      "DECIMAL= 4.5"])

caso("TC-07", "paquetes", "Persistencia",
     "Guardar paquetes (con '|' en un dato), cerrar y reabrir el programa",
     "Proceso 1: registrar P1 con origen 'Alma|cen' y P2; modificar estado de P2. Proceso 2: listar()",
     "Tras reiniciar se recuperan los 2 paquetes, en el mismo orden, con '|' convertido a '/' desde el registro",
     [["""
from paquetes import registrar, modificar
registrar("p1", "Alma|cen", "Bodega", 2)
registrar("p2", "A", "B", 3)
modificar("p2", "estado", "En tránsito")
""", ""],
      ["""
from paquetes import listar, orden
listar()
print("IDS=", orden)
""", ""]],
     ["[P1] Alma/cen -> Bodega | Exprés | Registrado",
      "[P2] A -> B | Urgente | En tránsito",
      "IDS= ['P1', 'P2']"])

caso("TC-08", "grafo / tabla_hash", "Persistencia",
     "Rutas y ubicaciones sin rutas sobreviven al reinicio",
     "Proceso 1: crear A..E, ruta A-B 5 km. Proceso 2: agregar_ruta('C','A',2); Dijkstra C->B",
     "Tras reiniciar, C (sin rutas) sigue en el grafo, se le puede conectar y Dijkstra da C-A-B = 7.0",
     [[SETUP + """
rutas.agregar_ruta("A", "B", 5)
""", ""],
      ["""
from grafo import rutas
print("C_EXISTE=", rutas.adyacencia.existe("C"))
rutas.agregar_ruta("C", "A", 2)
rutas.mostrar_rutas()
r = rutas.ruta_mas_corta("C", "B")
print("CB=", r[0], r[1])
""", ""]],
     ["C_EXISTE= True", "Ruta agregada exitosamente.", "A (Almacen): B 5.0 km, C 2.0 km",
      "CB= ['C', 'A', 'B'] 7.0"])

caso("TC-09", "grafo", "Algoritmo (Dijkstra)",
     "Camino más corto con atajo caro, ubicación aislada y origen = destino",
     "Rutas A-B 1, B-C 1, A-C 5, C-D 2; consultar A->D, A->E (aislada), A->A",
     "A->D = A,B,C,D con 4.0 km (no usa el atajo A-C de 5); A->E sin ruta; A->A = 0",
     [[SETUP + """
rutas.agregar_ruta("A", "B", 1)
rutas.agregar_ruta("B", "C", 1)
rutas.agregar_ruta("A", "C", 5)
rutas.agregar_ruta("C", "D", 2)
r = rutas.ruta_mas_corta("A", "D")
print("RESULTADO=", r[0], r[1])
print("SINRUTA=", rutas.ruta_mas_corta("A", "E"))
r3 = rutas.ruta_mas_corta("A", "A")
print("MISMO=", r3[0], r3[1])
""", ""]],
     ["RESULTADO= ['A', 'B', 'C', 'D'] 4.0", "No existe una ruta disponible.",
      "SINRUTA= None", "MISMO= ['A'] 0"])

caso("TC-10", "grafo / tabla_hash", "Eliminación",
     "Eliminar una ubicación borra sus conexiones y su registro, también tras reiniciar",
     "Proceso 1: A-B, B-C; eliminar_ubicacion('B'). Proceso 2: revisar ubicaciones y rutas",
     "B desaparece de la tabla, del archivo y de las conexiones de A y C",
     [[SETUP + """
from tabla_hash import ubicaciones
rutas.agregar_ruta("A", "B", 1)
rutas.agregar_ruta("B", "C", 1)
rutas.eliminar_ubicacion("B")
print("B=", ubicaciones.buscar("B"))
""", ""],
      ["""
from grafo import rutas
from tabla_hash import ubicaciones
print("B_DESPUES=", ubicaciones.buscar("B"))
print("A_CONEXIONES=", len(rutas.adyacencia.buscar("A")), "C_CONEXIONES=", len(rutas.adyacencia.buscar("C")))
rutas.consultar_rutas("A")
""", ""]],
     ["Ubicación eliminada.", "B= None", "B_DESPUES= None",
      "A_CONEXIONES= 0 C_CONEXIONES= 0", "Esta ubicación no tiene conexiones."])

caso("TC-11", "cola_prioridad", "Flujo normal",
     "Orden de atención por prioridad, con empates por orden de llegada",
     "Prioridades p1=1, p2=3, p3=2, p4=3; encolar en ese orden; atender hasta vaciar; atender con cola vacía",
     "Orden P2 P4 P3 P1 (Urgente primero, empate P2/P4 por llegada); luego 'No hay paquetes pendientes'",
     [["""
from paquetes import registrar
from cola_prioridad import ColaPrioridad
registrar("p1", "A", "B", 1)
registrar("p2", "A", "B", 3)
registrar("p3", "A", "B", 2)
registrar("p4", "A", "B", 3)
c = ColaPrioridad()
for i in ["p1", "p2", "p3", "p4"]:
    c.encolar(i)
print("TAM=", c.cantidad())
c.mostrar_cola()
c.ver_siguiente()
atendidos = []
while c.cantidad() > 0:
    atendidos.append(c.desencolar()[0])
print("ORDEN_ATENCION=", " ".join(atendidos))
c.desencolar()
""", ""]],
     ["TAM= 4", "1 . P2 | A -> B | Urgente", "Siguiente paquete: P2",
      "ORDEN_ATENCION= P2 P4 P3 P1", "Error: No hay paquetes pendientes."])

caso("TC-12", "cola_prioridad / paquetes", "Integración",
     "Eliminar un paquete que ya está en la cola; cambiar prioridad con el paquete en cola",
     "encolar p1 y p2; eliminar('p1') confirmando 's'; desencolar(). Aparte: subir p3 a Urgente estando en cola",
     "La cola ignora el paquete eliminado y atiende P2; tras modificar prioridad, el nuevo orden se respeta",
     [["""
from paquetes import registrar, eliminar, modificar
from cola_prioridad import ColaPrioridad
registrar("p1", "A", "B", 3)
registrar("p2", "A", "B", 1)
registrar("p3", "A", "B", 1)
c = ColaPrioridad()
c.encolar("p1"); c.encolar("p2"); c.encolar("p3")
eliminar("p1")
modificar("p3", "prioridad", 3)
c.desencolar()
c.desencolar()
print("RESTANTES=", c.cantidad())
""", "s\n"]],
     ["Paquete eliminado.", "Paquete atendido: P3", "Paquete atendido: P2", "RESTANTES= 0"])

caso("TC-13", "paquetes / grafo", "Integración",
     "Ruta más corta de un paquete usando nombres, IDs y ubicaciones no registradas",
     "p1 'Almacen'->'Centro' (nombres); p3 'A'->'D' (IDs); p2 con origen 'Mercurio'",
     "p1 y p3 muestran su ruta; p2 avisa que el origen no está registrado",
     [[SETUP + """
from paquetes import registrar, consultar_ruta_paquete
rutas.agregar_ruta("A", "B", 1)
rutas.agregar_ruta("B", "C", 1)
rutas.agregar_ruta("C", "D", 2)
registrar("p1", "Almacen", "Centro", 2)
registrar("p2", "Mercurio", "Centro", 1)
registrar("p3", "A", "D", 1)
consultar_ruta_paquete("p1")
consultar_ruta_paquete("p2")
consultar_ruta_paquete("p3")
""", ""]],
     ["A (Almacen) -> B (Bodega) -> C (Centro)", "Distancia total: 2.0 km",
      "Error: el origen 'Mercurio' no está registrado como ubicación.",
      "A (Almacen) -> B (Bodega) -> C (Centro) -> D (Destino)", "Distancia total: 4.0 km"])

caso("TC-14", "main (menú rutas)", "Flujo normal + inválidas",
     "Menú completo de rutas, incluida la opción NUEVA 9 (ruta más corta entre dos ubicaciones)",
     "stdin: 'x' y '99' en el menú; agregar A y B; ruta A-B 7 km; opción 9 A→B; eliminar ruta; opción 9 sin ruta; salir",
     "Rechaza 'x' y 99; la opción 9 muestra A->B 7.0 km; tras eliminar la ruta avisa que no hay ruta; sale con despedida",
     [["MAIN", "x\n99\n2\n1\nA\nAlmacen\n1\nB\nBodega\n2\nA\nB\n7\n9\nA\nB\n8\nA\nB\n9\nA\nB\n0\n0\n"]],
     ["Error: Debes introducir un número entero.",
      "Error: Selecciona una opción entre 0 y 3.",
      ["Ubicación agregada exitosamente.", 2], "Ruta agregada exitosamente.",
      "RUTA MÁS CORTA", "A (Almacen) -> B (Bodega)", "Distancia total: 7.0 km",
      "Ruta eliminada.", "No existe una ruta disponible.",
      "Gracias por utilizar NexLogistics"])

caso("TC-15", "main (menús paquetes y cola)", "Flujo normal",
     "Menú de paquetes (registrar, modificar estado por número, cancelar y confirmar eliminación) y menú de cola (NUEVO)",
     "stdin: registrar P1 y P2; consultar; listar; modificar estado de P2 (opción 2); eliminar P2 con 'n' y con 's'; cola: encolar, ver, atender x2, mostrar, cantidad",
     "Todas las opciones responden; la cola vacía avisa sin fallar; sale con despedida",
     [["MAIN", "1\n1\np1\nAlmacen\nBodega\n3\n1\np2\nAlmacen\nBodega\n1\n2\np1\n3\n4\np2\nestado\n2\n5\np2\nn\n5\np2\ns\n0\n3\n1\np1\n2\n3\n3\n4\n5\n0\n0\n"]],
     ["Registrado: [P1] Almacen -> Bodega | Urgente | Registrado",
      "Actualizado: [P2] Almacen -> Bodega | Estándar | En tránsito",
      "Eliminación cancelada.", "Paquete eliminado.",
      "Paquete agregado: P1", "Siguiente paquete: P1", "Paquete atendido: P1",
      "Error: No hay paquetes pendientes.", "Error: No hay paquetes en la cola.",
      "Paquetes en cola: 0", "Gracias por utilizar NexLogistics"])

caso("TC-16", "todos", "Restricción del proyecto",
     "Análisis estático: ningún módulo usa diccionarios, conjuntos, tuplas, zip, enumerate, .items()/.keys()/.values()",
     "Se recorre el árbol sintáctico (ast) de los 7 módulos",
     "0 violaciones",
     [["""
import ast, os
carpeta = os.environ["PYTHONPATH"]
archivos = ["Archivos", "manejo_de_excepciones", "tabla_hash", "grafo", "paquetes", "cola_prioridad", "main"]
llamadas = ["dict", "set", "frozenset", "tuple", "zip", "enumerate"]
metodos = ["items", "keys", "values"]
violaciones = []
for nombre in archivos:
    arbol = ast.parse(open(os.path.join(carpeta, nombre + ".py"), encoding="utf-8").read())
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Dict) or isinstance(nodo, ast.DictComp):
            violaciones.append(nombre + ": diccionario, línea " + str(nodo.lineno))
        elif isinstance(nodo, ast.Set) or isinstance(nodo, ast.SetComp):
            violaciones.append(nombre + ": conjunto, línea " + str(nodo.lineno))
        elif isinstance(nodo, ast.Tuple):
            violaciones.append(nombre + ": tupla, línea " + str(nodo.lineno))
        elif isinstance(nodo, ast.Call):
            if isinstance(nodo.func, ast.Name) and nodo.func.id in llamadas:
                violaciones.append(nombre + ": " + nodo.func.id + "(), línea " + str(nodo.lineno))
            if isinstance(nodo.func, ast.Attribute) and nodo.func.attr in metodos:
                violaciones.append(nombre + ": ." + nodo.func.attr + "(), línea " + str(nodo.lineno))
print("MODULOS_REVISADOS=", len(archivos))
print("VIOLACIONES=", len(violaciones))
for v in violaciones:
    print("  ", v)
""", ""]],
     ["MODULOS_REVISADOS= 7", "VIOLACIONES= 0"])

caso("TC-17", "paquetes / grafo / tabla_hash", "Archivos dañados",
     "Arrancar con paquetes.txt, datos_rutas.txt y ubicaciones.txt con basura, duplicados y formato viejo",
     "Archivos con: líneas sin separadores, prioridad 7, ID repetido, estado 'Volando', distancia 'abc' / negativa, ruta a ubicación inexistente, formato antiguo '—>'",
     "Arranca sin caerse, carga solo lo válido y avisa cuántas líneas omitió",
     [["""
open("paquetes.txt", "w", encoding="utf-8").write("basura sin separadores\\nP9|A|B|7|Registrado\\nP1|A|B|2|Registrado\\nP1|C|D|1|Registrado\\nP2|A|B|1|Volando\\n\\n")
open("ubicaciones.txt", "w", encoding="utf-8").write("A : Almacen\\nB : Bodega\\nmalformada\\n\\n")
open("datos_rutas.txt", "w", encoding="utf-8").write("A|B|abc\\nA|B|-4\\nA|B|3\\nXX|A|3\\nA —> B —— 5km\\n")
from paquetes import listar, orden
from grafo import rutas
listar()
print("N=", len(orden))
rutas.mostrar_rutas()
""", ""]],
     [["Error: se omitieron 4 línea(s) dañadas de paquetes.txt.", 1],
      "[P1] A -> B | Exprés | Registrado", "N= 1",
      "Error: se omitieron 4 línea(s) dañadas de datos_rutas.txt.",
      "A (Almacen): B 3.0 km", "B (Bodega): A 3.0 km"])

caso("TC-18", "Archivos", "Biblioteca de archivos",
     "Crear archivo vacío, agregar línea y lista (con acentos y '—'), leer, archivo inexistente",
     "crear_archivo; agregar_linea('hola ñ —'); agregar_lista(['x','y']); leer_lineas; leer_lineas/leer_archivo de un archivo que no existe",
     "El archivo nace vacío, conserva acentos y símbolos, y el archivo inexistente no lanza excepción",
     [["""
import Archivos
Archivos.crear_archivo("t.txt")
print("VACIO=", len(Archivos.leer_lineas("t.txt")))
Archivos.agregar_linea("t.txt", "hola ñ —")
Archivos.agregar_lista("t.txt", ["x\\n", "y\\n"])
print("LINEAS=", Archivos.leer_lineas("t.txt"))
print("INEXISTENTE=", Archivos.leer_lineas("no_existe.txt"))
Archivos.leer_archivo("no_existe.txt")
""", ""]],
     ["VACIO= 0", "LINEAS= ['hola ñ —', 'x', 'y']", "INEXISTENTE= []", "NO EXISTE EL ARCHIVO"])


def ejecutar_caso(c):
    carpeta = tempfile.mkdtemp(dir=TEMPORAL)
    salida_total = ""
    for fase in c[6]:
        codigo, entrada = fase[0], fase[1]
        if codigo == "MAIN":
            comando = [sys.executable, os.path.join(CODIGO, "main.py")]
        else:
            comando = [sys.executable, "-c", codigo]
        try:
            r = subprocess.run(comando, input=entrada, capture_output=True, text=True,
                               encoding="utf-8", cwd=carpeta, timeout=60)
            salida_total = salida_total + r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            salida_total = salida_total + "\nTraceback: TIMEOUT (posible ciclo infinito)\n"

    problemas = []
    lineas = salida_total.split("\n")
    observado = []
    for esperado in c[7]:
        if isinstance(esperado, list):
            texto, veces = esperado[0], esperado[1]
        else:
            texto, veces = esperado, 1
        cuantas = salida_total.count(texto)
        if cuantas < veces:
            problemas.append("falta '" + texto + "' (x" + str(veces) + ", hubo " + str(cuantas) + ")")
        else:
            for linea in lineas:
                if texto in linea:
                    resumen = texto if veces == 1 else texto + " (x" + str(cuantas) + ")"
                    observado.append(resumen)
                    break
    for prohibido in c[8]:
        if prohibido in salida_total:
            problemas.append("apareció '" + prohibido + "'")

    estado = "PASS" if len(problemas) == 0 else "FAIL"
    return [estado, observado, problemas, salida_total]


def main():
    filas = []
    pasan = 0
    for c in CASOS:
        r = ejecutar_caso(c)
        if r[0] == "PASS":
            pasan = pasan + 1
        filas.append([c, r])
        print(c[0], r[0], "-", c[3])
        if r[0] == "FAIL":
            for p in r[2]:
                print("     ", p)
            print("   --- salida ---")
            print("\n".join(r[3].split("\n")[-25:]))

    print("\nRESUMEN:", pasan, "PASS de", len(CASOS))

    # matriz en Markdown
    md = ["| ID | Módulo | Tipo | Caso | Entrada / acción | Resultado esperado | Resultado obtenido | Estado |",
          "|---|---|---|---|---|---|---|---|"]
    for fila in filas:
        c, r = fila[0], fila[1]
        if r[0] == "PASS":
            obtenido = "Coincide: " + "; ".join(r[1])
        else:
            obtenido = "Falló: " + "; ".join(r[2])
        celdas = [c[0], c[1], c[2], c[3], c[4], c[5], obtenido, "**" + r[0] + "**"]
        celdas = [x.replace("|", "\\|").replace("\n", " ") for x in celdas]
        md.append("| " + " | ".join(celdas) + " |")
    destino = os.path.join(CODIGO, "matriz_pruebas.md")
    with open(destino, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("Matriz escrita en", destino)
    if pasan != len(CASOS):
        sys.exit(1)


main()
