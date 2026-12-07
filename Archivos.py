# 1. CREAR UN ARCHIVO PARA ESCRITURA

# 'w' permite crear un archivo o reemplazar su contenido
archivo = open("archivoTexto.txt", 'w')

# Ciclo para escribir varias lineas
for i in range(1, 11):
    archivo.write("\n Linea " + str(i))

# Cerrar el archivo
archivo.close()


# ============================================
# 2. CREAR UN ARCHIVO EN OTRA CARPETA
# ============================================

# Indicar la ruta donde se guardara el archivo
archivo = open("C:/carpeta/archivoTexto2.txt", 'w')

# Escribir informacion
for i in range(1, 11):
    archivo.write("\n Linea " + str(i))

# Cerrar el archivo
archivo.close()


# ============================================
# 3. AGREGAR DATOS A UN ARCHIVO EXISTENTE
# ============================================

# 'a' permite agregar informacion sin borrar lo anterior
archivo = open("archivoTexto.txt", 'a')

# Agregar informacion mediante un ciclo
for i in range(1, 11):
    archivo.write("\n Linea " + str(i))

# Agregar informacion adicional
archivo.write("\n Agregar datos")
archivo.write("\n Nueva informacion")
archivo.write("\n Fin de los datos")

# Cerrar el archivo
archivo.close()


# ============================================
# 4. AGREGAR UNA LISTA DE DATOS
# ============================================

# Crear una lista con informacion
datos = [
    "\n Dato 1",
    "\n Dato 2",
    "\n Dato 3",
    "\n Dato 4"
]

# Abrir el archivo en modo agregar
archivo = open("archivoTexto.txt", 'a')

# Escribir los elementos de la lista
archivo.writelines(datos)

# Cerrar el archivo
archivo.close()

# ============================================
# 5. AGREGAR DATOS UTILIZANDO WITH
# ============================================

# Crear una lista de informacion
datos = [
    "\n Dato 5",
    "\n Dato 6",
    "\n Dato 7"
]

# Abrir el archivo utilizando with
with open("archivoTexto.txt", 'a') as archivo:

    # Escribir los datos de la lista
    archivo.writelines(datos)

# El archivo se cierra automaticamente al terminar WITH

# ============================================
# 6. ABRIR UN ARCHIVO PARA LECTURA
# ============================================

try:

    # Abrir el archivo en modo lectura
    archivo = open("archivoTexto.txt", 'r')

    # Ciclo para leer todas las lineas
    while True:

        # Leer una linea del archivo
        linea = archivo.readline()

        # Si no hay mas informacion, terminar el ciclo
        if not linea:
            break

        # Mostrar la informacion
        print(linea)

    # Cerrar el archivo
    archivo.close()

# Capturar errores al intentar abrir el archivo
except IOError:

    print("\n NO EXISTE EL ARCHIVO")