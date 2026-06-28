import ctypes # Importa el módulo para trabajar con tipos de datos de C en Python
import random # Importa el módulo para generar números aleatorios

class Registro(ctypes.Structure): # Define una estructura de datos tipo C para manejar memoria de bajo nivel
    _fields_ = [("id", ctypes.c_ubyte), ("valor", ctypes.c_byte)] # Define campos: id como byte sin signo y valor como byte con signo

def generar_y_guardar_registros(nombre_archivo, cantidad=100): # Función para crear y guardar los datos
    ArrayRegistros = Registro * cantidad # Crea una clase que representa un arreglo de 'cantidad' registros
    registros = ArrayRegistros() # Instancia el arreglo en memoria
    for i in range(cantidad): # Bucle que se repite tantas veces como registros se definan
        registros[i].id = random.randint(1, 5) # Asigna un ID aleatorio entre 1 y 5 al registro actual
        registros[i].valor = random.randint(10, 40) # Asigna un valor aleatorio entre 10 y 40 al registro actual
    with open(nombre_archivo, "wb") as f: # Abre el archivo en modo escritura binaria ('wb')
        f.write(bytes(registros)) # Convierte el arreglo a bytes y lo guarda en el archivo
    print(f"Archivo '{nombre_archivo}' creado.") # Imprime confirmación de creación

if __name__ == "__main__": # Punto de entrada principal si el script se ejecuta directamente
    generar_y_guardar_registros("datos_estructurados.bin") # Llama a la función con el nombre del archivo