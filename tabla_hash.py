#Creación de la clase Tabla Hash para guardar y gestionar las rutas y ubicaciones del grafo.
class TablaHashUbicaciones:
    def __init__(self):
        #Creación del diccionario dentro de la clase para guardar.
        self.tabla = {}

#Método para insertar las ubicaciones y realizar las comparaciones.
    def insertar(self, clave, ubicacion):
        #Revisa si la clave ingresada aun no esta registrada en la tabla.
        if clave in self.tabla:
        #Mensaje en caso de que ya esxista la ubicación.
            print("La ubicación ya existe")
        else:
        #En caso de que no exista la clave realiza el registro dentro de la tabla.
            self.tabla[clave] = ubicacion
            print("Ubicación agregada exitosamente.")

#Método para buscar la ubicación por medio de la clave.
    def buscar(self, clave):
    #Realiza la busqueda y en caso de que si este dentro de la tabla la retorna.
        return self.tabla.get(clave)
    
#Metodo de busqueda por medio del nombre.
    def buscar_id(self, nombre):
        #Realiza el recorrido por toda la tabla en busca del nombre que se busca.
        for clave, ubicacion in self.tabla.items():
            if ubicacion.lower() == nombre.strip().lower(): #Aplicación del .lower para convertir las letras a minusculas.
               #Si se encuentra la ubicación se retorna.
                return clave 
        return None #en caso de que no se encuentre retorna None

#Método para mostrar las ubicaciones agregadas a la tabla.
    def mostrar(self):
        #Recorre la tabla
        for clave, ubicacion in self.tabla.items():
            #Imprime lo que encuentra
            print(clave, ":", ubicacion)

#Se crea el objeto.
ubicaciones = TablaHashUbicaciones()