import ctypes
import random

class Registro(ctypes.Structure):
    _fields_ = [("id", ctypes.c_ubyte), ("valor", ctypes.c_byte)]

def generar_y_guardar_registros(nombre_archivo, cantidad=100):
    ArrayRegistros = Registro * cantidad
    registros = ArrayRegistros()
    for i in range(cantidad):
        registros[i].id = random.randint(1, 5)
        registros[i].valor = random.randint(10, 40)
    with open(nombre_archivo, "wb") as f:
        f.write(bytes(registros))
    print(f"Archivo '{nombre_archivo}' creado.")

if __name__ == "__main__":
    generar_y_guardar_registros("datos_estructurados.bin")