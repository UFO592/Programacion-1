#juego del gato

import numpy as np

#------------------------------------------------------------
def mostrar_tablero(tablero):
    print('\n    1   2   3')
    
    for fila in range(3):
        print(f'{fila + 1}   ' + ' | '.join(tablero[fila]))
        
        if fila <2:
            print('   ---+---+---')
    
    print()
#-------------------------------------------------------------
def jugada(tablero,jugador):
    while True:
        try:
            fila = int(input(f' jugador {jugador}, fila [1-3]: '))
            columna = int(input('columna [1-3]: '))
            
            if (fila>=1 and fila <=3) and (columna>=1 and columna<=3):
                
                


tablero = np.full((3,3),' ')

mostrar_tablero(tablero)


