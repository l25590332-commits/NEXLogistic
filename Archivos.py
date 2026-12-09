# ============================================
# LIBRERIA PARA MANEJO DE ARCHIVOS DE TEXTO
# ============================================

# 1. CREAR UN ARCHIVO PARA ESCRITURA

def crear_archivo(nombre):
    archivo = open(nombre, 'w')

    for i in range(1, 11):
        archivo.write("\n Linea " + str(i))

    archivo.close()


# ============================================
# 2. CREAR UN ARCHIVO EN OTRA CARPETA
# ============================================

def crear_archivo_ruta(ruta):
    archivo = open(ruta, 'w')

    for i in range(1, 11):
        archivo.write("\n Linea " + str(i))

    archivo.close()


# ============================================
# 3. AGREGAR DATOS A UN ARCHIVO EXISTENTE
# ============================================

def agregar_datos(nombre):
    archivo = open(nombre, 'a')

    for i in range(1, 11):
        archivo.write("\n Linea " + str(i))

    archivo.write("\n Agregar datos")
    archivo.write("\n Nueva informacion")
    archivo.write("\n Fin de los datos")

    archivo.close()


# ============================================
# 4. AGREGAR UNA LISTA DE DATOS
# ============================================

def agregar_lista(nombre, datos):
    archivo = open(nombre, 'a')

    archivo.writelines(datos)

    archivo.close()


# ============================================
# 5. AGREGAR DATOS UTILIZANDO WITH
# ============================================

def agregar_with(nombre, datos):
    with open(nombre, 'a') as archivo:
        archivo.writelines(datos)


# ============================================
# 6. ABRIR UN ARCHIVO PARA LECTURA
# ============================================

def leer_archivo(nombre):
    try:
        archivo = open(nombre, 'r')

        while True:
            linea = archivo.readline()

            if not linea:
                break

            print(linea)

        archivo.close()

    except IOError:
        print("\n NO EXISTE EL ARCHIVO")