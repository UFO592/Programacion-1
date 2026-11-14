import numpy as np
import random

#----------------------------------------------------------------
def tablero_inicial(cantidad):
    

    cantidad = np.random.randint(1, cantidad+1)
    posiciones = np.random.choice(cantidad, size=cantidad, replace=False)
    
    for posicion in posiciones:
        if posicion > 0:
            luces[posicion - 1] = 1-luces[posicion - 1]
        if posicion < cantidad - 1:
            luces[posicion + 1] = 1-luces[posicion + 1]
        luces[posicion] = 1-luces[posicion]
    
    
#------------------------------------------------------------------

cantidad = 10
win= False
res = ''
luces = np.zeros(cantidad, dtype=np.uint8)

tablero_inicial(cantidad)

while True:
    #Visualisacion de las luces
    print("\nPosición:", end=" ")
    for i in range(luces.size):
        print(f"{i + 1:>3}", end=" ")
    
    print("\nEstado:  ", end=" ")
    for luz in luces:
        simbolo = "●" if luz == True else "○"
        print(f"{simbolo:>3}", end=" ")
    
    print("\n● Encendida   ○ Apagada")
    
    while True:
        try:
            n = int(input('\nEscoge una posicion: '))
            
            if n>=1 and n<=10:
                break
            else:
                print(f'ERROR. Tiene que ser un valor dentro de la cantidad de luces [1,{cantidad}]')
            
        except ValueError:
            print(f'ERROR. Tiene que ser un numero entero que dentro del rango [1,{cantidad}]')

    luces[n-1] = True ^ luces[n-1]
    if n!=1:
        luces[n-2] = True ^ luces[n-2]
    if n<10:
        luces[n] = True ^ luces[n]
    
    if all(luces)==True:
        win= True
        print('\nFelcidades, ganaste.\n')
    
    while win==True:
        if win==True:
            res = input('quieres jugar otravez? [S/N]  ').upper()
            
            if res=='S' or res=='N':
                break
            else:
                print('ERROR. Esta no es una respuesta valida [S,N]')
    
    if res=='N':
        break
    elif res=='S':
        luces = np.zeros(cantidad, dtype=np.uint8)
        tablero_inicial(cantidad)
        win = False
        res = ''
        
            
        
        
    