# BITACORA_PRUEBAS — NexLogistics

**Fecha de ejecución:** 2026-12-09 · **Python:** 3.13 · **Ejecutor:** `python3 pruebas.py`
**Resultado global:** 18 casos ejecutados — **18 PASS / 0 FAIL**

Cada caso corre en un proceso nuevo y en una carpeta vacía (los `.txt` no se contaminan entre casos). Los casos de persistencia usan dos procesos seguidos (guardar → cerrar → reabrir). El estado PASS/FAIL se calcula comparando la salida real del programa con los textos esperados; además, cualquier `Traceback` marca el caso como FAIL.

## 5.1 Matriz de Casos de Prueba

Cubre flujo normal (TC-01, 08, 09, 11, 14, 15, 18), vacío (TC-02), duplicados (TC-03), inexistentes (TC-04), entradas inválidas (TC-05, 06), persistencia (TC-07, 08, 10, 17), integración entre módulos (TC-12, 13) y la restricción de no usar diccionarios (TC-16).

| ID | Módulo | Tipo | Caso | Entrada / acción | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|---|---|---|---|
| TC-01 | paquetes | Flujo normal | Registrar, consultar y listar un paquete | registrar('p1','Almacen','Bodega',3); consultar('p1'); listar() | Se registra como P1 (ID en mayúsculas); consultar y listar lo muestran; 1 paquete | Coincide: Registrado: [P1] Almacen -> Bodega \| Urgente \| Registrado; [P1] Almacen -> Bodega \| Urgente \| Registrado (x3); TOTAL= 1 ORDEN= ['P1'] | **PASS** |
| TC-02 | paquetes / grafo / cola | Límite: vacío | ID vacío, origen en blanco, listas vacías y ubicación vacía | registrar('', ..); registrar('P1','  ','B',1); listar() sin datos; desencolar() sin datos; agregar_ubicacion('', 'X') | Cada operación muestra su error; ninguna lanza excepción | Coincide: Error: el ID no puede estar vacío. (x2); Error: origen y destino son obligatorios.; No hay paquetes registrados.; Error: No hay paquetes pendientes.; Error: La cola está vacía.; Error: No hay paquetes en la cola.; Error: el ID y el nombre de la ubicación no pueden estar vacíos. (x2); No hay ubicaciones registradas. | **PASS** |
| TC-03 | paquetes / grafo / cola | Límite: duplicados | Paquete, ubicación, ruta (también en sentido inverso) y cola duplicados | registrar P1 tres veces (p1, P1, ' p1 '); agregar_ubicacion('a'); agregar_ruta A-B y B-A; encolar p1 y P1 | Cada duplicado se rechaza con su mensaje; solo queda 1 paquete | Coincide: Error: Paquete 'P1' ya existe. (x2); Error: Ubicación 'A' ya existe.; Error: Ruta 'B - A' ya existe.; Error: Paquete en la cola 'P1' ya existe.; TOTAL= 1 COLA= 1 | **PASS** |
| TC-04 | paquetes / grafo / cola | Límite: inexistentes | Operaciones sobre paquetes, ubicaciones y rutas que no existen | consultar/eliminar/modificar('zz'); agregar_ruta('A','X'); eliminar_ruta A-B sin ruta; consultar_rutas('X'); Dijkstra hacia 'X'; eliminar_ubicacion('X'); encolar('zz') | Todas devuelven 'no encontrado' sin excepción | Coincide: Error: Paquete 'ZZ' no encontrado. (x5); Error: Ubicación 'X' no encontrado. (x5); Error: Ruta 'A - B' no encontrado. | **PASS** |
| TC-05 | paquetes / grafo | Entradas inválidas (funciones) | Prioridad 9, '2', True; ID None/número; campo y estado inválidos; distancia 0, -5, 'abc', nan; ruta de A a A | registrar(..., 9 / '2' / True); registrar(None..); modificar(campo raro / estado 'Volando' / prioridad 0 / origen '  '); agregar_ruta(peso 0, -5, 'abc', nan); agregar_ruta('A','A',3) | Cada entrada inválida se rechaza con su mensaje y el paquete válido 'ok' se registra | Coincide: Error: la prioridad debe ser 1, 2 o 3. (x3); Error: ID, origen y destino deben ser texto. (x2); Registrado: [OK]; Error: campo inválido.; Error: valor inválido para estado.; Error: valor inválido para prioridad.; Error: valor inválido para origen.; Error: la distancia debe ser un número mayor que cero. (x4); Error: una ruta necesita dos ubicaciones distintas. | **PASS** |
| TC-06 | manejo_de_excepciones | Entradas inválidas (teclado) | Opción con texto / fuera de rango; decimal con texto, 0, negativo, nan e inf | stdin: abc, 9, -1, 2  y  abc, 0, -3, nan, inf, 4.5 | Repite la pregunta hasta recibir un valor válido: opción 2 y decimal 4.5 | Coincide: Error: Debes introducir un número entero.; Error: Selecciona una opción entre 0 y 5. (x2); OPCION= 2; Error: Debes introducir un número válido. (x3); Error: El valor debe ser mayor que cero. (x2); DECIMAL= 4.5 | **PASS** |
| TC-07 | paquetes | Persistencia | Guardar paquetes (con '\|' en un dato), cerrar y reabrir el programa | Proceso 1: registrar P1 con origen 'Alma\|cen' y P2; modificar estado de P2. Proceso 2: listar() | Tras reiniciar se recuperan los 2 paquetes, en el mismo orden, con '\|' convertido a '/' desde el registro | Coincide: [P1] Alma/cen -> Bodega \| Exprés \| Registrado; [P2] A -> B \| Urgente \| En tránsito; IDS= ['P1', 'P2'] | **PASS** |
| TC-08 | grafo / tabla_hash | Persistencia | Rutas y ubicaciones sin rutas sobreviven al reinicio | Proceso 1: crear A..E, ruta A-B 5 km. Proceso 2: agregar_ruta('C','A',2); Dijkstra C->B | Tras reiniciar, C (sin rutas) sigue en el grafo, se le puede conectar y Dijkstra da C-A-B = 7.0 | Coincide: C_EXISTE= True; Ruta agregada exitosamente.; A (Almacen): B 5.0 km, C 2.0 km; CB= ['C', 'A', 'B'] 7.0 | **PASS** |
| TC-09 | grafo | Algoritmo (Dijkstra) | Camino más corto con atajo caro, ubicación aislada y origen = destino | Rutas A-B 1, B-C 1, A-C 5, C-D 2; consultar A->D, A->E (aislada), A->A | A->D = A,B,C,D con 4.0 km (no usa el atajo A-C de 5); A->E sin ruta; A->A = 0 | Coincide: RESULTADO= ['A', 'B', 'C', 'D'] 4.0; No existe una ruta disponible.; SINRUTA= None; MISMO= ['A'] 0 | **PASS** |
| TC-10 | grafo / tabla_hash | Eliminación | Eliminar una ubicación borra sus conexiones y su registro, también tras reiniciar | Proceso 1: A-B, B-C; eliminar_ubicacion('B'). Proceso 2: revisar ubicaciones y rutas | B desaparece de la tabla, del archivo y de las conexiones de A y C | Coincide: Ubicación eliminada.; B= None; B_DESPUES= None; A_CONEXIONES= 0 C_CONEXIONES= 0; Esta ubicación no tiene conexiones. | **PASS** |
| TC-11 | cola_prioridad | Flujo normal | Orden de atención por prioridad, con empates por orden de llegada | Prioridades p1=1, p2=3, p3=2, p4=3; encolar en ese orden; atender hasta vaciar; atender con cola vacía | Orden P2 P4 P3 P1 (Urgente primero, empate P2/P4 por llegada); luego 'No hay paquetes pendientes' | Coincide: TAM= 4; 1 . P2 \| A -> B \| Urgente; Siguiente paquete: P2; ORDEN_ATENCION= P2 P4 P3 P1; Error: No hay paquetes pendientes. | **PASS** |
| TC-12 | cola_prioridad / paquetes | Integración | Eliminar un paquete que ya está en la cola; cambiar prioridad con el paquete en cola | encolar p1 y p2; eliminar('p1') confirmando 's'; desencolar(). Aparte: subir p3 a Urgente estando en cola | La cola ignora el paquete eliminado y atiende P2; tras modificar prioridad, el nuevo orden se respeta | Coincide: Paquete eliminado.; Paquete atendido: P3; Paquete atendido: P2; RESTANTES= 0 | **PASS** |
| TC-13 | paquetes / grafo | Integración | Ruta más corta de un paquete usando nombres, IDs y ubicaciones no registradas | p1 'Almacen'->'Centro' (nombres); p3 'A'->'D' (IDs); p2 con origen 'Mercurio' | p1 y p3 muestran su ruta; p2 avisa que el origen no está registrado | Coincide: A (Almacen) -> B (Bodega) -> C (Centro); Distancia total: 2.0 km; Error: el origen 'Mercurio' no está registrado como ubicación.; A (Almacen) -> B (Bodega) -> C (Centro) -> D (Destino); Distancia total: 4.0 km | **PASS** |
| TC-14 | main (menú rutas) | Flujo normal + inválidas | Menú completo de rutas, incluida la opción NUEVA 9 (ruta más corta entre dos ubicaciones) | stdin: 'x' y '99' en el menú; agregar A y B; ruta A-B 7 km; opción 9 A→B; eliminar ruta; opción 9 sin ruta; salir | Rechaza 'x' y 99; la opción 9 muestra A->B 7.0 km; tras eliminar la ruta avisa que no hay ruta; sale con despedida | Coincide: Error: Debes introducir un número entero.; Error: Selecciona una opción entre 0 y 3.; Ubicación agregada exitosamente. (x2); Ruta agregada exitosamente.; RUTA MÁS CORTA; A (Almacen) -> B (Bodega); Distancia total: 7.0 km; Ruta eliminada.; No existe una ruta disponible.; Gracias por utilizar NexLogistics | **PASS** |
| TC-15 | main (menús paquetes y cola) | Flujo normal | Menú de paquetes (registrar, modificar estado por número, cancelar y confirmar eliminación) y menú de cola (NUEVO) | stdin: registrar P1 y P2; consultar; listar; modificar estado de P2 (opción 2); eliminar P2 con 'n' y con 's'; cola: encolar, ver, atender x2, mostrar, cantidad | Todas las opciones responden; la cola vacía avisa sin fallar; sale con despedida | Coincide: Registrado: [P1] Almacen -> Bodega \| Urgente \| Registrado; Actualizado: [P2] Almacen -> Bodega \| Estándar \| En tránsito; Eliminación cancelada.; Paquete eliminado.; Paquete agregado: P1; Siguiente paquete: P1; Paquete atendido: P1; Error: No hay paquetes pendientes.; Error: No hay paquetes en la cola.; Paquetes en cola: 0; Gracias por utilizar NexLogistics | **PASS** |
| TC-16 | todos | Restricción del proyecto | Análisis estático: ningún módulo usa diccionarios, conjuntos, tuplas, zip, enumerate, .items()/.keys()/.values() | Se recorre el árbol sintáctico (ast) de los 7 módulos | 0 violaciones | Coincide: MODULOS_REVISADOS= 7; VIOLACIONES= 0 | **PASS** |
| TC-17 | paquetes / grafo / tabla_hash | Archivos dañados | Arrancar con paquetes.txt, datos_rutas.txt y ubicaciones.txt con basura, duplicados y formato viejo | Archivos con: líneas sin separadores, prioridad 7, ID repetido, estado 'Volando', distancia 'abc' / negativa, ruta a ubicación inexistente, formato antiguo '—>' | Arranca sin caerse, carga solo lo válido y avisa cuántas líneas omitió | Coincide: Error: se omitieron 4 línea(s) dañadas de paquetes.txt.; [P1] A -> B \| Exprés \| Registrado; N= 1; Error: se omitieron 4 línea(s) dañadas de datos_rutas.txt.; A (Almacen): B 3.0 km; B (Bodega): A 3.0 km | **PASS** |
| TC-18 | Archivos | Biblioteca de archivos | Crear archivo vacío, agregar línea y lista (con acentos y '—'), leer, archivo inexistente | crear_archivo; agregar_linea('hola ñ —'); agregar_lista(['x','y']); leer_lineas; leer_lineas/leer_archivo de un archivo que no existe | El archivo nace vacío, conserva acentos y símbolos, y el archivo inexistente no lanza excepción | Coincide: VACIO= 0; LINEAS= ['hola ñ —', 'x', 'y']; INEXISTENTE= []; NO EXISTE EL ARCHIVO | **PASS** |

## 5.2 Síntesis de Hallazgos

**Cómo se verificó cada uno.** *Reproducido* = lo ejecuté contra tu código original y observé la falla (evidencia abajo). *Revisión de código* = lo identifiqué leyendo el código; la corrección quedó cubierta por el caso de prueba indicado. Ningún hallazgo marcado como reproducido se dedujo solo por lectura.

### Archivos.py

| # | Hallazgo / error | Causa raíz | Corrección aplicada | Verificación |
|---|---|---|---|---|
| A-1 | `crear_archivo` escribía "Linea 1 … Linea 10" al crear el archivo. `guardar_rutas` lo usaba para "vaciar" `datos_rutas.txt` y lo dejaba lleno de basura. | La función era un ejercicio de demostración de clase y se reutilizó como "crear archivo vacío". | `crear_archivo` ahora crea o vacía el archivo sin escribir nada. Se eliminó `agregar_datos` (también era demo con texto fijo). | **Reproducido** (R-2). TC-18, TC-08 |
| A-2 | `ImportError: cannot import name 'agregar_linea'`: el sistema **no arrancaba**. | `grafo.py` importa `agregar_linea`, que no existía en la librería. | Se creó `agregar_linea(nombre, linea)`; además `escribir_lineas` y `leer_lineas`. | **Reproducido** (R-1). TC-01 … TC-18 |
| A-3 | Acentos, "ñ" y "—" podían fallar o guardarse mal según el sistema operativo. | `open()` sin `encoding`: usa la codificación del sistema (p. ej. cp1252 en Windows). | Todos los `open()` usan `encoding="utf-8"`. La lectura usa `errors="replace"` para que un byte dañado no tire el programa. | Revisión de código. TC-18, TC-17 |
| A-4 | `leer_archivo` mostraba una línea en blanco extra tras cada línea. | `print(linea)` imprimía la línea que ya traía `\n`. | Se imprime `linea.rstrip("\n")`. | Revisión de código. TC-18 |

### manejo_de_excepciones.py

| # | Hallazgo / error | Causa raíz | Corrección aplicada | Verificación |
|---|---|---|---|---|
| E-1 | `solicitar_decimal` aceptaba `nan` y devolvía `nan` como distancia. | `float("nan")` es válido para Python y `nan <= 0` es falso, así que pasaba la validación `valor <= 0`. | Se rechazan `nan`, `inf` y `-inf` antes de validar el signo. | **Reproducido** (R-6). TC-06 |
| E-2 | Los parámetros `min` y `max` de `solicitar_opcion` tapaban las funciones nativas `min()` / `max()` dentro de la función. | Nombres de parámetros iguales a funciones de Python. | Renombrados a `minimo` / `maximo`. | Revisión de código. TC-06 |

### tabla_hash.py

| # | Hallazgo / error | Causa raíz | Corrección aplicada | Verificación |
|---|---|---|---|---|
| T-1 | Usaba un diccionario nativo (`self.tabla = {}`) y `.items()`. | Incumple el requisito de rediseñar sin diccionarios. | Nueva clase `TablaHash` hecha a mano: lista de cubetas con entradas `[clave, valor]`, función hash propia con `ord()` y rehash automático cuando n > 2m. `TablaHashUbicaciones` hereda de ella. | TC-16 (análisis estático: 0 violaciones) |
| T-2 | `ubicaciones.txt` quedaba con una línea en blanco al inicio y sin salto al final. | `insertar` escribía `"\n" + clave : nombre` (el salto iba al principio). | Se escribe `clave : nombre` + `\n` con `agregar_linea`; la carga ignora líneas vacías o mal formadas. | **Reproducido** (R-2). TC-17 |
| T-3 | Eliminar una ubicación del grafo la dejaba viva en la tabla y en el archivo ("ubicación fantasma"). Reaparecía al reiniciar. | La tabla no tenía operación `eliminar` y `GrafoRutas.eliminar_ubicacion` solo tocaba su propio diccionario. | `eliminar` en `TablaHash`; `eliminar_ubicacion` en la tabla de ubicaciones reescribe el archivo. | Revisión de código. TC-10 |
| T-4 | `insertar` imprimía "agregada exitosamente" y actualizaba la memoria **antes** de escribir el archivo; si la escritura fallaba, memoria y archivo quedaban distintos. Un `except Exception` genérico ocultaba cualquier error. | Orden incorrecto de operaciones y captura demasiado amplia. | Primero se guarda en el archivo; solo si funciona se actualiza la memoria. Se captura únicamente `IOError`. | Revisión de código. TC-03 |
| T-5 | Solo se podía buscar una ubicación por nombre exacto; si el usuario escribía el ID, "no estaba registrado". | `buscar_id` comparaba únicamente contra nombres. | Nuevo `resolver(texto)`: acepta ID o nombre. `consultar_ruta_paquete` lo usa. | Revisión de código. TC-13 |

### grafo.py

| # | Hallazgo / error | Causa raíz | Corrección aplicada | Verificación |
|---|---|---|---|---|
| G-1 | **El programa se caía al reiniciar** si existía al menos una ruta guardada: `ValueError: not enough values to unpack`. | Formato incompatible: `guardar_rutas` escribe `A —> B —— 5.0km` pero `cargar_rutas` esperaba `ORIGEN —— DESTINO —— PESO` y además hacía `float("5.0km")`. Nunca podía leer lo que él mismo escribía. | Formato único `ORIGEN\|DESTINO\|KM`. La carga valida cada línea y omite (avisando cuántas) las dañadas o del formato viejo. | **Reproducido** (R-2). TC-08, TC-17 |
| G-2 | Una ubicación registrada sin rutas se perdía del grafo al reiniciar: `agregar_ruta` respondía "Ubicación no encontrada" aunque sí existía. | `cargar_rutas` solo creaba nodos para ubicaciones que aparecían en alguna ruta. | Al iniciar se crean primero **todos** los nodos desde la tabla de ubicaciones y luego se cargan las rutas. | **Reproducido** (R-3). TC-08 |
| G-3 | `eliminar_ubicacion` no guardaba los cambios ni borraba la ubicación de la tabla/archivo (ver T-3). | Solo modificaba el diccionario del grafo en memoria. | Quita las conexiones en ambos sentidos, elimina el nodo y la ubicación, y llama a `guardar_rutas`. | Revisión de código. TC-10 |
| G-4 | `eliminar_rutas` imprimía "Ruta eliminada." aunque esa ruta no existiera. | No verificaba que la conexión existiera antes de borrar. | Verifica existencia: si no hay ruta, muestra "Ruta 'A - B' no encontrado." (método renombrado `eliminar_ruta`). | Revisión de código. TC-04, TC-14 |
| G-5 | Dijkstra costaba O(V³), aunque el docstring decía O(V² + E) (el comentario de `paquetes.py` ya lo señalaba como V³). | `visitados` era una lista y `ubicacion not in visitados` recorre la lista completa dentro de un doble ciclo. | `visitados` es una lista de booleanos indexada por posición (con una `TablaHash` auxiliar nombre→posición). Ahora sí O(V² + E). | Revisión de código. TC-09 |
| G-6 | `mostrar_rutas` imprimía estructuras crudas (`[('B', 5.0)]`); `agregar_ruta` pedía la distancia **antes** de revisar que la ruta ya existiera; `agregar_ruta` aceptaba distancias como `nan`. | Salida sin formato; orden de validaciones; falta de validación del peso. | Salida legible `A (Almacen): B 5.0 km`; se valida todo antes de pedir/usar la distancia; `_peso_valido` rechaza `nan`, `inf`, `bool` y texto. | Revisión de código. TC-05, TC-08 |
| G-7 | Los métodos mezclaban lógica con `input()`, lo que impedía probarlos de forma aislada. | Diseño original. | Los métodos reciben parámetros y devuelven `True/False`; el menú es quien pide los datos. | TC-03, TC-04, TC-05 |

### paquetes.py

| # | Hallazgo / error | Causa raíz | Corrección aplicada | Verificación |
|---|---|---|---|---|
| P-1 | Los datos con `\|` cambiaban al reiniciar: se veía `Al\|ma` en memoria pero `Al/ma` tras recargar. | El `\|` solo se reemplazaba al **escribir** el archivo, no en la memoria. | `_limpiar()` reemplaza `\|` por `/` al registrar y modificar, así memoria y archivo son iguales. | **Reproducido** (R-5). TC-07 |
| P-2 | Usaba diccionarios (`paquetes = {}`, `PRIORIDADES = {…}`, un diccionario por paquete) y `dict(zip(...))` para cargar. | Incumple el requisito del rediseño. | Cada paquete es una lista `[ID, origen, destino, prioridad, estado]` con constantes `C_*`; `paquetes` es una `TablaHash`; `PRIORIDADES` es una lista indexada por nivel; el orden de registro se lleva en la lista `orden`. | TC-16 |
| P-3 | `cargar_paquetes` aceptaba estados inválidos y un ID repetido sobrescribía al anterior en silencio. | Validaba solo el largo de la línea y la prioridad. | Valida largo, ID no vacío, prioridad, estado y duplicados; cuenta las líneas omitidas y avisa. | Revisión de código. TC-17 |
| P-4 | Para cambiar el estado había que teclear el texto exacto (`En tránsito`, con acento). | El menú pedía texto libre y `modificar` comparaba literal. | El menú muestra los estados numerados y se elige por número. | Revisión de código. TC-15 |
| P-5 | `consultar_ruta_paquete` fallaba (`AttributeError`) si el ID no era texto, y solo resolvía origen/destino por nombre exacto. | Sin validación de tipo; usaba solo `buscar_id`. | Valida tipo, usa `resolver` (ID o nombre) y distingue si falla el origen o el destino. | Revisión de código. TC-13 |
| P-6 | `except (AttributeError, TypeError)` genérico en `registrar`/`modificar` escondía errores de programación y devolvía un mensaje poco claro. | Se usaba la excepción como validación. | Se validan los tipos con `isinstance` antes de operar y cada error tiene su propio mensaje. | Revisión de código. TC-05 |

### cola_prioridad.py

| # | Hallazgo / error | Causa raíz | Corrección aplicada | Verificación |
|---|---|---|---|---|
| C-1 | **`KeyError`** al usar la cola si se había eliminado un paquete que estaba encolado. | La cola guarda IDs y consultaba `paquetes[id]` sin comprobar que siguiera existiendo. | `_depurar()` quita de la cola los paquetes que ya no existen antes de cada operación. | **Reproducido** (R-4). TC-12 |
| C-2 | `encolar("p1")` respondía "Paquete 'p1' no encontrado" aunque P1 existía. | `consultar`/`registrar` normalizan el ID a mayúsculas, pero `encolar` no. | `encolar` aplica `strip().upper()`. | **Reproducido** (R-5). TC-03, TC-11 |
| C-3 | El bubble sort recorría siempre todas las pasadas, incluso con la cola ya ordenada. | Faltaba la bandera de intercambio. | Se agregó `cambio`: si una pasada no intercambia nada, termina (O(n) en el mejor caso). Mantiene el orden de llegada en empates. | Revisión de código. TC-11 |
| C-4 | Cambiar la prioridad de un paquete ya encolado no se reflejaba. | La cola solo ordenaba al encolar. | `ver_siguiente`, `desencolar` y `mostrar_cola` reordenan (barato gracias a C-3). | Revisión de código. TC-12 |
| C-5 | Usaba diccionarios (`paquetes[id]["prioridad"]`). | Requisito del rediseño. | Usa `paquetes.buscar(id)[C_PRIORIDAD]`. | TC-16 |

### main.py (menús)

| # | Hallazgo / error | Causa raíz | Corrección aplicada | Verificación |
|---|---|---|---|---|
| M-1 | **Opción faltante:** `GrafoRutas.ruta_mas_corta` solo era accesible a través de un paquete; no se podía consultar la ruta más corta entre dos ubicaciones directamente. | No existía entrada de menú para ese método. | Se agregó la opción **9. Consultar ruta más corta entre dos ubicaciones** en el menú de rutas. | TC-14 |
| M-2 | **Módulo sin acceso:** `ColaPrioridad` no estaba en ningún menú, no se podía usar. | El menú principal solo tenía paquetes y rutas. | Se agregó **3. Cola de prioridad** al menú principal, con submenú: agregar, ver siguiente, atender, mostrar y cantidad. | TC-15 |
| M-3 | Ctrl+C o fin de la entrada mostraban un `Traceback`. | `menu()` no capturaba `KeyboardInterrupt` / `EOFError`. | Se capturan en el arranque y se cierra con un mensaje. | Revisión de código |
| M-4 | La opción de rutas "agregar ruta" pedía la distancia aunque alguna ubicación no existiera. | Ver G-6. | El menú valida primero que existan ambas ubicaciones. | TC-14 |

## Evidencia "antes" (ejecutada contra el código original)

Se extrajo tu código original sin modificar. Solo en R-2 a R-5 se añadió a `Archivos.py` un parche de 3 líneas con `agregar_linea` para poder superar el `ImportError` de R-1 y llegar a las demás fallas.

| Ref. | Qué se ejecutó | Resultado observado |
|---|---|---|
| R-1 | `import grafo` | `ImportError: cannot import name 'agregar_linea' from 'Archivos'` |
| R-2 | Registrar dos ubicaciones y una ruta; revisar archivos; reiniciar | `datos_rutas.txt` contenía ` Linea 1`, ` Linea 2`… en vez de la ruta; `ubicaciones.txt` empezaba con una línea vacía; al reiniciar: `ValueError: not enough values to unpack (expected 3, got 1)` |
| R-3 | Con `ubicaciones.txt` con A y B (sin rutas), `agregar_ruta` A→B | `Error: Ubicación 'A' no encontrado.` aunque A existe |
| R-4 | Registrar P1 y P2, encolar ambos, eliminar P1, `desencolar()` | `KeyError: 'P1'` |
| R-5 | `registrar('p1','Al\|ma','B',3)`; `encolar('p1')`; recargar | `Error: Paquete 'p1' no encontrado.`; en memoria `Al\|ma`, tras recargar `Al/ma`; `crear_archivo` escribió `'\n Linea 1\n Linea 2…'` |
| R-6 | `solicitar_decimal` con entrada `nan` | Devolvió `nan` |

## Alcance y supuestos

- **Nombres de archivo:** tus códigos llegaron en un solo bloque. Los separé así: `Archivos.py`, `cola_prioridad.py`, `grafo.py`, `main.py`, `manejo_de_excepciones.py`, `paquetes.py`, `tabla_hash.py` (los de importación vienen de tus propios `import`; `cola_prioridad.py` y `main.py` son nombres que yo asigné).
- **Formato de `datos_rutas.txt` cambió** a `ORIGEN|DESTINO|KM`. El formato anterior nunca pudo cargarse (G-1), así que no se pierden datos válidos.
- **"Sin funciones nativas":** lo interpreté como no usar diccionarios, conjuntos, tuplas, `zip`, `enumerate`, `.items()/.keys()/.values()`. Sí se usan `len`, `range`, `str`, `int`, `float`, `isinstance`, `ord`, `.strip`, `.split`, `.join`, `.upper`, `.lower`, `.replace`, `.append`, `.pop`, `.remove`, `.reverse`, `.center`. Las clases de Python guardan sus atributos internamente en estructuras propias del lenguaje; eso no se puede evitar y no se usa de forma explícita. TC-16 lo verifica automáticamente.
- **Fuera de alcance de estas pruebas:** rendimiento con miles de registros y concurrencia (dos programas escribiendo los mismos `.txt` a la vez).
