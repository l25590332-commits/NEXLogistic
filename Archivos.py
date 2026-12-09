# ============================================
# LIBRERIA PARA MANEJO DE ARCHIVOS DE TEXTO
# ============================================
# Todas las funciones usan UTF-8 para que acentos, "ñ" y símbolos
# funcionen igual en cualquier sistema operativo.


# 1. CREAR (O VACIAR) UN ARCHIVO
# Complejidad: O(1)
def crear_archivo(nombre):
    archivo = open(nombre, 'w', encoding="utf-8")
    archivo.close()


# 2. CREAR (O VACIAR) UN ARCHIVO EN OTRA CARPETA
# Complejidad: O(1)
def crear_archivo_ruta(ruta):
    crear_archivo(ruta)


# 3. AGREGAR UNA LISTA DE DATOS AL FINAL DEL ARCHIVO
# Complejidad: O(k), k = datos agregados
def agregar_lista(nombre, datos):
    archivo = open(nombre, 'a', encoding="utf-8")
    archivo.writelines(datos)
    archivo.close()


# 4. AGREGAR DATOS UTILIZANDO WITH
# Complejidad: O(k)
def agregar_with(nombre, datos):
    with open(nombre, 'a', encoding="utf-8") as archivo:
        archivo.writelines(datos)


# 5. AGREGAR UNA SOLA LINEA (agrega el salto de línea por su cuenta)
# Complejidad: O(1)
def agregar_linea(nombre, linea):
    agregar_with(nombre, [linea + "\n"])


# 6. REESCRIBIR EL ARCHIVO COMPLETO CON UNA LISTA DE LINEAS
# Complejidad: O(n), n = líneas
def escribir_lineas(nombre, lineas):
    with open(nombre, 'w', encoding="utf-8") as archivo:
        for linea in lineas:
            archivo.write(linea + "\n")


# 7. LEER EL ARCHIVO Y DEVOLVER SUS LINEAS (sin saltos y sin líneas vacías)
#    Si el archivo no existe devuelve una lista vacía.
#    errors="replace" evita que un byte dañado tire el programa.
# Complejidad: O(n)
def leer_lineas(nombre):
    lineas = []
    try:
        with open(nombre, 'r', encoding="utf-8", errors="replace") as archivo:
            while True:
                linea = archivo.readline()
                if not linea:
                    break
                linea = linea.strip()
                if linea != "":
                    lineas.append(linea)
    except FileNotFoundError:
        return []
    except IOError:
        print("Error: no se pudo leer el archivo '" + nombre + "'.")
    return lineas


# 8. MOSTRAR UN ARCHIVO EN PANTALLA
# Complejidad: O(n)
def leer_archivo(nombre):
    try:
        with open(nombre, 'r', encoding="utf-8", errors="replace") as archivo:
            while True:
                linea = archivo.readline()
                if not linea:
                    break
                print(linea.rstrip("\n"))
    except IOError:
        print("\n NO EXISTE EL ARCHIVO")
