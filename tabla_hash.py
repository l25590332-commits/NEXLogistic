class TablaHashUbicaciones:
    def __init__(self):
        self.tabla = {}

    def insertar(self, clave, ubicacion):
        if clave in self.tabla:
            print("La ubicación ya existe")
        else:
            self.tabla[clave] = ubicacion
            print("Ubicación agregada exitosamente.")

    def buscar(self, clave):
        return self.tabla.get(clave)

    def buscar_id(self, nombre):
        for clave, ubicacion in self.tabla.items():
            if ubicacion.lower() == nombre.strip().lower():
                return clave
        return None

    def mostrar(self):
        for clave, ubicacion in self.tabla.items():
            print(clave, ":", ubicacion)

ubicaciones = TablaHashUbicaciones()