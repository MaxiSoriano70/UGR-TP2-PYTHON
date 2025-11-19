import json
import os

class Estudiante:
    def __init__(self, legajo, nombre, edad, materia):
        self.legajo = legajo
        self.nombre = nombre
        self.edad = edad
        self.materia = materia

    def to_dict(self):
        return {
            "legajo": self.legajo,
            "nombre": self.nombre,
            "edad": self.edad,
            "materia": self.materia
        }


class SistemaAcademico:
    def __init__(self, archivo="estudiantes.json"):
        self.archivo = archivo
        self.estudiantes = []
        self.cargar_datos()

    def cargar_datos(self):
        if os.path.exists(self.archivo):
            try:
                with open(self.archivo, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.estudiantes = [Estudiante(**e) for e in data]
            except json.JSONDecodeError:
                print("Error al leer el archivo JSON. Iniciando vacío.")
                self.estudiantes = []
        else:
            self.estudiantes = []

    def guardar_datos(self):
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump([e.to_dict() for e in self.estudiantes], f, indent=4, ensure_ascii=False)

    def generar_legajo(self):
        if not self.estudiantes:
            return 1001
        return max(e.legajo for e in self.estudiantes) + 1

    def agregar_estudiante(self, nombre, edad, materia):
        legajo = self.generar_legajo()
        nuevo = Estudiante(legajo, nombre, edad, materia)
        self.estudiantes.append(nuevo)
        self.guardar_datos()
        return legajo

    def listar_estudiantes(self):
        return self.estudiantes

    def buscar_por_legajo(self, legajo):
        return next((e for e in self.estudiantes if e.legajo == legajo), None)

    def actualizar_estudiante(self, legajo, nombre=None, edad=None, materia=None):
        estudiante = self.buscar_por_legajo(legajo)
        if estudiante:
            if nombre:
                estudiante.nombre = nombre
            if edad:
                estudiante.edad = edad
            if materia:
                estudiante.materia = materia
            self.guardar_datos()
            return True
        return False

    def eliminar_estudiante(self, legajo):
        estudiante = self.buscar_por_legajo(legajo)
        if estudiante:
            self.estudiantes.remove(estudiante)
            self.guardar_datos()
            return True
        return False

def mostrar_menu():
    print("\n===== SISTEMA DE GESTIÓN DE ESTUDIANTES =====")
    print("1. Registrar nuevo estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Buscar estudiante por legajo")
    print("4. Actualizar información de un estudiante")
    print("5. Eliminar estudiante")
    print("6. Salir")
    print("=============================================")


def main():
    sistema = SistemaAcademico()
    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Debe ingresar un número válido.")
            continue
        if opcion == 1:
            nombre = input("Nombre completo: ")
            try:
                edad = int(input("Edad: "))
            except ValueError:
                print("La edad debe ser un número.")
                continue

            materia = input("Materia: ")

            legajo = sistema.agregar_estudiante(nombre, edad, materia)
            print(f"Estudiante registrado con legajo {legajo}")

        elif opcion == 2:
            estudiantes = sistema.listar_estudiantes()
            if not estudiantes:
                print("No hay estudiantes registrados.")
            else:
                print("\n--- LISTA DE ESTUDIANTES ---")
                for e in estudiantes:
                    print(f"Legajo: {e.legajo} | Nombre: {e.nombre} | Edad: {e.edad} | Materia: {e.materia}")
        elif opcion == 3:
            try:
                legajo = int(input("Ingrese el legajo: "))
            except ValueError:
                print("Debe ingresar un número.")
                continue
            est = sistema.buscar_por_legajo(legajo)
            if est:
                print(f"Encontrado: {est.nombre} | Edad: {est.edad} | Materia: {est.materia}")
            else:
                print("No existe un estudiante con ese legajo.")
        elif opcion == 4:
            try:
                legajo = int(input("Legajo del estudiante a modificar: "))
            except ValueError:
                print("Ingrese un número válido.")
                continue

            est = sistema.buscar_por_legajo(legajo)
            if not est:
                print("No existe un estudiante con ese legajo.")
                continue

            print(f"Datos actuales: {est.nombre} | {est.edad} | {est.materia}")

            print("\nDeje en blanco lo que NO quiera modificar.")

            nuevo_nombre = input("Nuevo nombre: ").strip()
            nuevo_nombre = nuevo_nombre if nuevo_nombre else None

            nueva_edad_input = input("Nueva edad: ").strip()
            nueva_edad = None
            if nueva_edad_input:
                try:
                    nueva_edad = int(nueva_edad_input)
                except ValueError:
                    print("La edad debe ser un número. Se mantiene la anterior.")

            nueva_materia = input("Nueva materia: ").strip()
            nueva_materia = nueva_materia if nueva_materia else None

            sistema.actualizar_estudiante(legajo, nuevo_nombre, nueva_edad, nueva_materia)
            print("Estudiante actualizado correctamente.")
        elif opcion == 5:
            try:
                legajo = int(input("Legajo a eliminar: "))
            except ValueError:
                print("Ingrese un número válido.")
                continue

            if sistema.eliminar_estudiante(legajo):
                print("Estudiante eliminado correctamente.")
            else:
                print("No existe un estudiante con ese legajo.")
        elif opcion == 6:
            print("Saliendo del sistema... ¡Hasta luego!")
            break

        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    main()
