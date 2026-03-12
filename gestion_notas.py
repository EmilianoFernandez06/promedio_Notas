import json

class Alumno:
    def __init__(self, nombre, registro=None):
        # Estas son las "propiedades" del objeto
        self.nombre = nombre
        self.registro = registro if registro else {}
        self.promedio = 0.0

    # Este es un "método" (una función que solo los Alumnos tienen)
    def calcular_promedio(self):
        if self.registro:
            self.promedio = sum(self.registro.values()) / len(self.registro)
        else:
            self.promedio = 0.0
        return self.promedio

# INTENTAMOS LEER EL ARCHIVO SI EXISTE
def cargar_archivo(nombre_archivo , nombre_alumno):  # AHORA GUARDAMOS TODOS LOS PASOS EN FUNCIONES PARA QUE SEA UN CODIGO MAS ORGANIZADO
    nombre_json = nombre_archivo.replace(".txt", ".json")
    try:
        with open(nombre_json, "r") as archivo:
            datos = json.load(archivo)  # Esto es para cargar los datos del archivo JSON al diccionario "datos", utilizando la función load() de la biblioteca json.
            print (f"Datos cargados del archivo {nombre_json} !! ")
            print(f"Datos cargados con exito !! ")
            return Alumno(datos["Alumno"], datos["Registro"]) # Esto es para devolver el diccionario "Registro" que se encuentra dentro del diccionario "datos", utilizando la clave "Registro" para acceder a él.
    except (FileNotFoundError, json.JSONDecodeError):
        print(f"No se encontro el archivo {nombre_archivo} , se creara un nuevo archivo al guardar los datos.")
    return  Alumno(nombre_alumno)  # Esto es para devolver un nuevo objeto de la clase Alumno con el nombre del alumno, en caso de que no se haya encontrado el archivo o haya habido un error al cargarlo.
#   PEDIMOS AL USUARIO QUE INGRESE EL NOMBRE DE MATERIA Y SU NOTA RESPECTIVO
def ingresar_datos(registro):
    while True:
        materia = input("Ingrese el nombre de la materia: ")
        try:
            nota = float(input("Ingrese la nota de la materia: "))
            if not (1 <= nota <= 10):
                print("Debes ingresar una nota que esté entre 1 y 10")
                continue

            registro[materia.strip().title()] = (nota)  # EL strip() y title() son para evitar errores al ingresar el nombre de la materia.

        except ValueError:
            print("Por favor , ingresa un numero valido para la nota.")
            continue

        while True:
            continuar = input("¿Desea ingresar otra materia (si/no)?: ")
            if continuar.lower() == "no":
                return registro
            elif continuar.lower() == "si":
                break
            else:
                print("Por favor , ingresa una respuesta valida (si/no).")
            

# VAMOS A GUARDAR LAS NOTAS EN UN ARCHIVO

def guardar_archivo(objeto_alumno, nombre_archivo):
    nombre_json = nombre_archivo.replace(".txt", ".json") # Esto es para crear el nombre del archivo JSON a partir del nombre del archivo de texto, reemplazando la extensión ".txt" por ".json".
    datos_completos = {

        "Alumno":objeto_alumno.nombre,
        "Registro":objeto_alumno.registro,
        "Promedio": objeto_alumno.calcular_promedio()
    }
    with open(nombre_json, "w") as archivo:  # El "w" es para escribir en el archivo, si el archivo no existe se crea, y si existe se sobreescribe.
        json.dump(datos_completos,archivo, indent=4) # Esto es para guardar el diccionario en el archivo JSON, utilizando la función dump() de la biblioteca json, y el parámetro indent=4 para darle formato al archivo JSON.
    
    print(f"Datos guardados con exito en el archivo {objeto_alumno.nombre}!!")