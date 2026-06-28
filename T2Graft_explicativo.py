import pygame, sys, serial, random # Importa las librerías necesarias: gráficos, sistema, puerto serie y azar
from pygame.locals import * # Importa constantes de Pygame para manejar eventos

SIMULACION = True # Variable de control para activar o desactivar la lectura de puerto real
ID_FILTRAR = 1 # ID específico que el programa esperará para graficar

ser = None # Inicializa la variable de conexión serial como vacía
if not SIMULACION: # Verifica si se debe usar hardware real
    try: # Intenta abrir el puerto COM2 a 2400 baudios
        ser = serial.Serial('COM2', 2400, timeout=1) 
        print("Conectado al puerto COM2.")
    except: # Si falla, muestra error y cierra el programa
        print("Error: No se pudo abrir el puerto COM2.")
        sys.exit()

pygame.init() # Inicializa todos los módulos de Pygame
sc = pygame.display.set_mode((475, 165)) # Crea la ventana de la aplicación con dimensiones fijas
pygame.display.set_caption("Data Logger - Defensa") # Define el título de la ventana

try: # Intenta cargar la imagen de fondo base
    Img = pygame.image.load('base.JPG').convert()
except: # Si no encuentra la imagen, cierra el programa con un mensaje
    print("Error: Asegúrate de que 'base.JPG' esté en la misma carpeta.")
    sys.exit()

aT = [0] * 30 # Crea una lista de 30 elementos en cero para almacenar los valores históricos
lOk = True # Bandera para mantener el bucle principal activo

def Pinta_Data(): # Define la función encargada de dibujar los gráficos en pantalla
    sc.blit(Img, (0, 0)) # Dibuja la imagen base en la posición 0,0
    nDX = 15; nDY = 39; nX = 0 # Inicializa offsets para el posicionamiento de las barras
    for nT in aT: # Recorre cada valor en el historial aT
        if nT < 10: nRGB = (0, 0, 255) # Si es menor a 10, el color de la barra es azul
        elif nT <= 25: nRGB = (0, 255, 0) # Si es hasta 25, es verde
        else: nRGB = (255, 0, 0) # Si es mayor a 25, es rojo
        
        altura = max(0, (nDY - nT) * 4) # Calcula la altura de la barra para ajustarla al gráfico
        pygame.draw.line(sc, nRGB, (nX + nDX, nDY * 4), (nX + nDX, altura), 10) # Dibuja la línea (barra)
        nX += 12 # Desplaza la siguiente barra 12 píxeles a la derecha
    pygame.display.flip() # Actualiza la pantalla completa con los nuevos dibujos

while lOk: # Bucle principal de ejecución
    id_recibido = 0 # Reinicia las variables de entrada en cada ciclo
    valor = 0
    
    if SIMULACION: # Lógica si estamos en modo simulación
        id_recibido = ID_FILTRAR # Asigna el ID que estamos buscando
        valor = random.randint(5, 33) # Genera un valor aleatorio de prueba
        pygame.time.delay(300) # Pausa el programa 300ms para visualizar mejor
    else: # Lógica si estamos leyendo de un puerto serie real
        linea = ser.readline().decode('utf-8', errors='ignore').strip() # Lee línea del serial
        if linea and ',' in linea: # Si hay datos y contienen una coma
            partes = linea.split(',') # Separa el ID del valor
            id_recibido, valor = int(partes[0]), int(partes[1]) # Convierte a enteros

    if id_recibido == ID_FILTRAR: # Si el dato recibido coincide con el ID que filtra
        for i in range(0, 29): # Desplaza todo el historial una posición a la izquierda
            aT[i] = aT[i+1]
        aT[29] = valor # Inserta el nuevo valor al final del historial
        Pinta_Data() # Llama a la función de redibujado

    for e in pygame.event.get(): # Escucha eventos del sistema (teclado/ratón)
        if e.type == QUIT: # Si se presiona cerrar ventana
            lOk = False # Rompe el bucle

if ser: ser.close() # Cierra el puerto serie si estaba abierto
pygame.quit() # Apaga Pygame
sys.exit() # Cierra el proceso de Python