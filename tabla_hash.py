import Archivos #Importa libreria para manejo de archivos.
#Creación de la clase Tabla Hash para guardar y gestionar las rutas y ubicaciones del grafo.

class TablaHashUbicaciones:  #Notación: 0(1) Crea el dicionario vacio sin importar los datos que se pongan despues.
    def __init__(self):
        #Creación del diccionario dentro de la clase para guardar.
        self.tabla = {}
        self.cargar_datos()  # Carga lo guardado en ejecuciones anteriores

#Método para insertar las ubicaciones y realizar las comparaciones.
#Notación: o(1) (el el peor caso o(n)) 
    def cargar_datos(self):
            try:
                with open("ubicaciones.txt", "r") as archivo:
                    for linea in archivo:
                        if " : " in linea:
                            clave, ubicacion = linea.strip().split(" : ", 1)
                            self.tabla[clave] = ubicacion
            except IOError:
                pass  
    def insertar(self, clave, ubicacion):
        try:
            # Revisa que ningún dato venga vacío.
            if not clave or not ubicacion:
                raise ValueError("La clave y la ubicación no pueden estar vacías.")

            # Revisa si la clave ya está registrada.
            if clave in self.tabla:
                print("La ubicación ya existe")
            else:
                # Registrar la ubicación en la tabla hash.
                self.tabla[clave] = str(ubicacion)
                print("Ubicación agregada exitosamente.")

                # Preparamos el dato dentro de una lista 
                dato_a_guardar = ["\n" + str(clave) + " : " + str(ubicacion)]

                # Llamamos la función de la plantilla.
                Archivos.agregar_with("ubicaciones.txt", dato_a_guardar)

        except Exception as e:
            print(f"Error al insertar: {e}")

#Método para buscar la ubicación por medio de la clave.
    def buscar(self, clave): #Notación: o(1) (el el peor caso o(n)) 
    #Realiza la busqueda y en caso de que si este dentro de la tabla la retorna.
        return self.tabla.get(clave)
    
#Metodo de busqueda por medio del nombre.
#Notación: o(n) Revisa elemento por elemento.
    def buscar_id(self, nombre):
        #Realiza el recorrido por toda la tabla en busca del nombre que se busca.
        for clave, ubicacion in self.tabla.items():
            if ubicacion.lower() == nombre.strip().lower(): #Aplicación del .lower para convertir las letras a minusculas.
               #Si se encuentra la ubicación se retorna.
                return clave 
        return None #en caso de que no se encuentre retorna None

#Método para mostrar las ubicaciones agregadas a la tabla.
#Notación: o(n) Recorre todos los elementos de la tabla.
    def mostrar(self):
        try:
            #Verifica si el diccionario está vacío antes de intentar recorrerlo.
            if not self.tabla:
                raise ValueError("La tabla de ubicaciones está vacía.")

            #Recorre la tabla.
            for clave, ubicacion in self.tabla.items():
                #Imprime lo que encuentra.
                print(clave, ":", ubicacion)

        except ValueError as e:
            print(f"[Aviso]: {e}")


#Se crea el objeto.
ubicaciones = TablaHashUbicaciones()

