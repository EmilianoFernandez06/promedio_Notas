#Importaciones de JSON
from gestion_notas import *

# PROGRAMA PRINCIPAL
#Pedimos el nombre del alumno para crear el nombre del archivo y asi poder cargar sus datos
alumno_nombre = input("Ingrese el nombre del alumno: ").strip().capitalize()
nombre_fichero = f"reporte_{alumno_nombre.lower()}.json" #Crea el nombre del archivo

objeto_alumno = cargar_archivo(nombre_fichero, alumno_nombre)  # Cargamos los datos del archivo al diccionario "registro"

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
        print(f"\n--- MATERIAS Y NOTAS DE {objeto_alumno.nombre.upper()} ---")
        if not objeto_alumno.registro:
            print("No se ingresaron materias ni notas del alumno.")
        else:
            for materia, nota in objeto_alumno.registro.items():
                print(f"Materia: {materia} - Nota: {nota}")  # items() es un metodo de los diccionarios que devuelve una lista de tuplas con las claves y los valores del diccionario,
                                                         # esto es útil para iterar sobre el diccionario y obtener tanto la clave como el valor en cada iteración.
    elif opcion == "2":
        print(f"\n--- AGREGAR O MODIFICAR MATERIA Y NOTA DE {objeto_alumno.nombre.upper()} ---")
        objeto_alumno.registro = ingresar_datos(objeto_alumno.registro)  # Pedimos al usuario que ingrese los datos de las materias y sus notas, y los guardamos en el diccionario "registro"
    
    elif opcion == "3":
        if objeto_alumno.registro:
            promedio = sum(objeto_alumno.registro.values()) / len(objeto_alumno.registro)

            print(f"\n--- ESTADÍSTICAS DE {objeto_alumno.nombre.upper()} ---")

            mejor_materia = max(objeto_alumno.registro, key=objeto_alumno.registro.get)  # Esto es para obtener la materia con la nota más alta, utilizando la función max() y el método get() del diccionario.
            mejor_nota = objeto_alumno.registro[mejor_materia]  # Esto es para obtener la nota de la mejor materia, utilizando el nombre de la materia como clave para acceder al valor en el diccionario.
    
            print(f"La mejor materia es {mejor_materia} con una nota de {mejor_nota}")
    
            peor_materia = min(objeto_alumno.registro, key=objeto_alumno.registro.get)  # Esto es para obtener la materia con la nota más baja, utilizando la función min() y el método get() del diccionario.
            peor_nota = objeto_alumno.registro[peor_materia]  # Esto es para obtener la nota de la peor materia, utilizando el nombre de la materia como clave para acceder al valor en el diccionario.
    
            print(f"La peor materia es {peor_materia} con una nota de {peor_nota}")
            guardar_archivo(objeto_alumno.registro, promedio, nombre_fichero, objeto_alumno.nombre)
        else:
            print("No se ingresaron materias ni notas del alumno .")
            
    elif opcion == "4":
        print(f"\n--- MATERIAS REPROBADAS DE {objeto_alumno.nombre.upper()} ---")
        materias_reprobadas = [materia for materia, nota in objeto_alumno.registro.items() if nota <= 6]
        if materias_reprobadas:
            print(f"Materias reprobadas: {', '.join(materias_reprobadas)}")
        else:
            print("¡Felicidades! , no tienes materias reprobadas.")

    elif opcion == "5":
        print(f"\n--- CAMBIAR ALUMNO ---")
        confirmar_guardar = input(f"¿Desea guardar los datos de {objeto_alumno.nombre} antes de cambiar al otro alumno ? si / no ")
        if confirmar_guardar.lower() == "si":
            if objeto_alumno.registro:
                promedio = sum(objeto_alumno.registro.values()) / len(objeto_alumno.registro)
                guardar_archivo(objeto_alumno.registro, promedio, nombre_fichero, objeto_alumno.nombre)
            else:
                print("No haydatos para guardar.")
        nuevo_nombre = input("Ingrese el nombre del alumno: ").strip().capitalize()
        nombre_fichero = f"reporte_{nuevo_nombre.lower()}.json" #Crea el nombre del archivo
        objeto_alumno = cargar_archivo(nombre_fichero, nuevo_nombre)
        print(f"¡Alumno {objeto_alumno.nombre} cambiado con éxito!")
    elif opcion == "6":
        print(f"\n--- SALIR ---")
        print (f"Elegiste la opcion de salir , ¡Hasta Luego!")
        break

#   ACA CALCULAMOS PROMEDIO Y LE PEDIMOS A LA MAQUINA QUE NOS DE LA MEJOR MATERIA Y SU NOTA.



