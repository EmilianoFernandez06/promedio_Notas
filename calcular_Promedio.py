#Importaciones de JSON
from gestion_notas import *

# DICCIONARIO
registro = {}

# PROGRAMA PRINCIPAL
#Pedimos el nombre del alumno para crear el nombre del archivo y asi poder cargar sus datos
alumno = input("Ingrese el nombre del alumno: ").strip().capitalize()
nombre_fichero = f"reporte_{alumno.lower()}.json" #Crea el nombre del archivo

registro = cargar_archivo(nombre_fichero)  # Cargamos los datos del archivo al diccionario "registro"

while True:
    print(f"---MENU DE OPCIONES---")
    print(f"1. Ver materias y notas")
    print(f"2. Agregar o modificar materia y nota")
    print(f"3. Ver estadisticas y guardar")
    print(f"4. Materias Reprobadas")
    print(f"5. Cambiar Alumno")
    print(f"6. Salir")

    opcion = input("Seleccione una opcion:")

    if opcion == "1":
        print(f"\n--- MATERIAS Y NOTAS DE {alumno.upper()} ---")
        if not registro:
            print("No se ingresaron materias ni notas del alumno.")
        else:
            for materia, nota in registro.items():
                print(f"Materia: {materia} - Nota: {nota}")  # items() es un metodo de los diccionarios que devuelve una lista de tuplas con las claves y los valores del diccionario,
                                                         # esto es útil para iterar sobre el diccionario y obtener tanto la clave como el valor en cada iteración.
    elif opcion == "2":
        print(f"\n--- AGREGAR O MODIFICAR MATERIA Y NOTA DE {alumno.upper()} ---")
        registro = ingresar_datos(registro)  # Pedimos al usuario que ingrese los datos de las materias y sus notas, y los guardamos en el diccionario "registro"
    
    elif opcion == "3":
        if len(registro) > 0:
            promedio = sum(registro.values()) / len(registro)

            print(f"\n--- ESTADÍSTICAS DE {alumno.upper()} ---")

            mejor_materia = max(registro, key=registro.get)  # Esto es para obtener la materia con la nota más alta, utilizando la función max() y el método get() del diccionario.
            mejor_nota = registro[mejor_materia]  # Esto es para obtener la nota de la mejor materia, utilizando el nombre de la materia como clave para acceder al valor en el diccionario.
    
            print(f"La mejor materia es {mejor_materia} con una nota de {mejor_nota}")
    
            peor_materia = min(registro, key=registro.get)  # Esto es para obtener la materia con la nota más baja, utilizando la función min() y el método get() del diccionario.
            peor_nota = registro[peor_materia]  # Esto es para obtener la nota de la peor materia, utilizando el nombre de la materia como clave para acceder al valor en el diccionario.
    
            print(f"La peor materia es {peor_materia} con una nota de {peor_nota}")
            guardar_archivo(registro, promedio, nombre_fichero,alumno)
        else:
            print("No se ingresaron materias ni notas del alumno .")
            
    elif opcion == "4":
        print(f"\n--- MATERIAS REPROBADAS DE {alumno.upper()} ---")
        materias_reprobadas = [materia for materia, nota in registro.items() if nota < 6]
        if materias_reprobadas:
            print(f"Materias reprobadas: {', '.join(materias_reprobadas)}")
        else:
            print("¡Felicidades! , no tienes materias reprobadas.")

    elif opcion == "5":
        print(f"\n--- CAMBIAR ALUMNO ---")
        confirmar_guardar = input(f"¿Desea guardar los datos de {alumno} antes de cambiar al otro alumno ? si / no ")
        if confirmar_guardar.lower() == "si":
            if registro:
                promedio = sum(registro.values()) / len(registro)
                guardar_archivo(registro, promedio, nombre_fichero,alumno)
            else:
                print("No haydatos para guardar.")
        alumno = input("Ingrese el nombre del alumno: ").strip().capitalize()
        nombre_fichero = f"reporte_{alumno.lower()}.txt" #Crea el nombre del archivo

        registro = cargar_archivo(nombre_fichero)  # Cargamos los datos del archivo al diccionario "registro"
        print(f"¡Alumno {alumno} cambiado con exito!")
    elif opcion == "6":
        print(f"\n--- SALIR ---")
        print (f"Elegiste la opcion de salir , ¡Hasta Luego!")
        break

#   ACA CALCULAMOS PROMEDIO Y LE PEDIMOS A LA MAQUINA QUE NOS DE LA MEJOR MATERIA Y SU NOTA.



