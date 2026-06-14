
class Persona:

    def __init__(self, nombre, edad, profesion):
        self.nombre = nombre
        self.edad = edad
        self.profesion = profesion

    def mostrar_datos(self):
        print("Información de la persona:")
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Profesión:", self.profesion)

    def presentarse(self):
        print(f"Hola, mi nombre es {self.nombre} y soy {self.profesion}.")



persona1 = Persona("nahomi", 25, "Ingeniera")
persona2 = Persona("carlos", 30, "programador")


print("----- PERSONA 1 -----")
persona1.mostrar_datos()
persona1.presentarse()


print("\n----- PERSONA 2 -----")
persona2.mostrar_datos()
persona2.presentarse()