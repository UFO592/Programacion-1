#JUEGO DE MEMORAMA EN 1D

import numpy as np
import random

#----------------------------------------------------------------------
def mostrar_tablero():
    print("\nPosición:", end=" ")
    for i in range(baraja.size):
        print(f"{i + 1:>3}", end=" ")
    
    print("\nPares:  ", end=" ")
    for i in baraja_ocul:
        print(f"{i:>3}", end=" ")
#----------------------------------------------------------------------

pares = 5
pares_resuletos = []
res = ''

baraja = np.zeros(pares*2,np.int8)
baraja_ocul = np.full(pares*2,'?')

baraja[::2] = np.arange(1,pares+1)
baraja[1::2] = np.arange(1,pares+1)
np.random. shuffle(baraja)


while True:
    
    mostrar_tablero()
    
    print()
          
    while True:
        try:
            opcion1 = int(input('Escoge una primera posicion: '))
            
            if opcion1>=1 and opcion1<=10 and  opcion1 not in pares_resuletos:
                break
            elif opcion1 in pares_resuletos:
                print('Esta posicion ya esta resuelta, por favor escoge otra')
            else:
                print('ERROR. Tiene que ser un numero dentro del rango [1,10]')
        except ValueError:
            print('ERROR. Tiene que ser un numero entero dentro del rango [1,10]')

# Seleccion del par a revelar         
    while True:
        try:
            opcion2 = int(input('\nEscoge una segunda posicion: '))
            
            if opcion2==opcion1:
                print('ERROR. No Puedes repetir el numero')
            elif opcion2>=1 and opcion2<=10 and opcion2 not in pares_resuletos:
                break
            elif opcion2 in pares_resuletos:
                print('Esta posicion ya esta resuelta, por favor escoge otra')
            else:
                print('ERROR. Tiene que ser un numero dentro del rango [1,10]')
        except ValueError:
            print('ERROR. Tiene que ser un numero entero dentro del rango [1,10]')

    opcion1 -= 1
    opcion2 -= 1
    baraja_ocul[opcion1] = baraja[opcion1]
    baraja_ocul[opcion2] = baraja[opcion2]
    
    mostrar_tablero()
    
    input('\npresiona un boton para continuar ')
    
    #muestra las posiciones que escogio el jugador
    if baraja[opcion1]!=baraja[opcion2]:
        baraja_ocul[opcion1] = '?'
        baraja_ocul[opcion2] = '?'
    else:
        pares_resuletos += [opcion1+1] + [opcion2+1]
    
    print(pares_resuletos)
        
    
    if '?' not in baraja_ocul:
        print('Felicidades,ganaste')
        while True:
            res = input('\nQuieres jugar otra vez? [S,N] ').upper()
            
            if res=='S' or res=='N':
                break
            else:
                print('ERROR. Esta no es una respuesta valida [S,N]')
            
    if res=='S':
        baraja_ocul = np.full(pares*2,'?')
        np.random. shuffle(baraja)
    elif res=='N':
        break

print('Gracias por jugar')
            


        
        
        
    


