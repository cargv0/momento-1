"""Gestor de notas de estudiantes. Diccionario:{nombre_estudiante: [lista de notas]}"""
def print(param):
    pass
def mostrar_menu():
    print("    Gestor de notas   ")
    print("1. regstra ingreso")
    print("2. registrar nota")
    print("ver el promedio")
    print("4.salir")





def registrarIngreso(estudiantes, nombre):
    if nombre in estudiantes
        print(f"{nombre} fue registrado exitosamente")
    else:
        estudiantes[nombre]=[]
        print(f"{nombre} fue registrado")

def registrarNota(estudiantes, nombre, nota):
    if nombre not in estudiantes:
        print("El estudiante no existe. Regístralo primero.")
    elif not 0 <= nota <= 5:
        print("La nota debe estar entre 0 y 5.")
    else: estudiantes[nombre].append(nota)
    print(f"Nota {nota} agregada a {nombre}.")
def calcular_promedio(estudiantes, nombre):
    if nombre not in estudiantes:
        print("El estudiante no existe.")
    elif len(estudiantes[nombre]) == 0:
        print(f"{nombre} aún no tiene notas.")
    else:
        notas = estudiantes[nombre]
        promedio = sum(notas) / len(notas)
        print(f"Promedio de {nombre}: {promedio:.2f}")
def main():
    estudiantes = {}
    opcion = ""


class ValueError:
    pass


while opcion != "4":
    mostrar_menu()
    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        nombre = input("Nombre del estudiante: ").strip()
        registrar_ingreso(estudiantes, nombre)
    elif opcion == "2":
        nombre = input("Nombre del estudiante: ").strip()
        try:
            nota = float(input("Nota (0 a 5): "))
            registrar_nota(estudiantes, nombre, nota)
        except ValueError:
            print("Debes escribir un número válido.")
    elif opcion == "3":
        nombre = input("Nombre del estudiante: ").strip()
        calcular_promedio(estudiantes, nombre)
    elif opcion == "4":
        print("¡Hasta la proxima¡")
    else:
        print("Opción no válida, por favor elija dentro de las opciones habiles")


if __name__ == "__main__": main()


