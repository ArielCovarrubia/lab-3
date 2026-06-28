import pygame, sys, serial, random
from pygame.locals import *

SIMULACION = True
ID_FILTRAR = 1

ser = None
if not SIMULACION:
    try:
        ser = serial.Serial('COM2', 2400, timeout=1)
        print("Conectado al puerto COM2.")
    except:
        print("Error: No se pudo abrir el puerto COM2.")
        sys.exit()

pygame.init()
sc = pygame.display.set_mode((475, 165))
pygame.display.set_caption("Data Logger - Defensa")

try:
    Img = pygame.image.load('base.JPG').convert()
except:
    print("Error: Asegúrate de que 'base.JPG' esté en la misma carpeta.")
    sys.exit()

aT = [0] * 30
lOk = True

def Pinta_Data():
    sc.blit(Img, (0, 0))
    nDX = 15; nDY = 39; nX = 0
    for nT in aT:
        if nT < 10: nRGB = (0, 0, 255)
        elif nT <= 25: nRGB = (0, 255, 0)
        else: nRGB = (255, 0, 0)
        
        altura = max(0, (nDY - nT) * 4)
        pygame.draw.line(sc, nRGB, (nX + nDX, nDY * 4), (nX + nDX, altura), 10)
        nX += 12
    pygame.display.flip()

while lOk:
    id_recibido = 0
    valor = 0
    
    if SIMULACION:
        id_recibido = ID_FILTRAR
        valor = random.randint(5, 33)
        pygame.time.delay(300)
    else:
        linea = ser.readline().decode('utf-8', errors='ignore').strip()
        if linea and ',' in linea:
            partes = linea.split(',')
            id_recibido, valor = int(partes[0]), int(partes[1])

    if id_recibido == ID_FILTRAR:
        for i in range(0, 29):
            aT[i] = aT[i+1]
        aT[29] = valor
        Pinta_Data()

    for e in pygame.event.get():
        if e.type == QUIT:
            lOk = False

if ser: ser.close()
pygame.quit()
sys.exit()