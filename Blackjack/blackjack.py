#JUEGO DEL 21

import random

#------------------------------------------------------------
def crear_baraja():
    for i in palos:
        for j in valores:
            baraja.append([j,i])
#------------------------------------------------------------
def dar_carta():
    random.shuffle(baraja)
    carta = baraja.pop()
    return carta
#------------------------------------------------------------
def dib_carta(valor,palo):
    print('+---------+')
    print(f'| {valor:<2}      |')
    print('|         |')
    print(f'|    {palo}    |')
    print('|         |')
    print(f'|      {valor:>2} |')
    print('+---------+')
#------------------------------------------------------------
def dib_carta_oculta():
    print("+---------+")
    print("|         |")
    print("|         |")
    print("|    ?    |")
    print("|         |")
    print("|         |")
    print("+---------+")
#------------------------------------------------------------
    


#VAIRABLES
baraja = []
valores = ['AS',2,3,4,5,6,7,8,9,10,'K','Q','J']
palos = ['♥','♦','♣','♠']
mano_jugador = []
mano_IA = []
win = 0
lose = 0
eleccion = 0
suma_jugador = 0
suma_IA = 0
aux = 0
res = ''
fin = True

#CICLO DEL JUEGO
crear_baraja()

for i in range(2):
        mano_jugador.append(dar_carta())
        mano_IA.append(dar_carta())

#muestra las cartas del jugador y una de la maquina
while True:
    print('Mano del jugador')
    for i in range(len(mano_jugador)):
        dib_carta(mano_jugador[i][0],mano_jugador[i][1])
    print()
    
    print('Mano de la maquina')
    dib_carta(mano_IA[1][0],mano_IA[1][1])
    for i in range(1,len(mano_IA)):
        dib_carta_oculta()
    
    print()
   
    print(suma_jugador)
    print(suma_IA)
#elegir accion
    while True:
        try:
            eleccion = int(input('1)Agarrar otra carta \n2)Pasar turno \n3)Plantarse\nR: '))
            
            if eleccion==1:
                mano_jugador.append(dar_carta())
                break
            elif eleccion==2 or eleccion==3:
                break
            else:
                print('ERROR. Opcion no valida, tiene que estar en el rango [1,2]')
        except ValueError:
            print('ERROR. Opcion no valida, tiene que ser un numero entero el en rango [1,2]')
#elegir accion
    mano_IA.append(dar_carta())
    
    #SUMA DE CARTAS
    suma_jugador = 0
    suma_IA = 0
    
    for i in range(len(mano_jugador)):
        if mano_jugador[i][0]=='Q' or mano_jugador[i][0]=='K' or mano_jugador[i][0]=='J':
            aux = 10
            suma_jugador += aux
        elif mano_jugador[i][0]=='AS':
            if suma_jugador<=10:
                aux = 11
                suma_jugador += aux
            else:
                aux = 1
                suma_jugador += aux
        else: 
            suma_jugador += mano_jugador[i][0]
    
    for i in range(len(mano_IA)):
        if mano_IA[i][0]=='Q' or mano_IA[i][0]=='K' or mano_IA[i][0]=='J':
            aux = 10
            suma_IA += aux
        elif mano_IA[i][0]=='AS':
            if suma_IA<=10:
                aux = 11
                suma_IA += aux
            else:
                aux = 1
                suma_IA += aux
        else: 
            suma_IA += mano_IA[i][0]
    print(suma_jugador)
    print(suma_IA)
    
    if suma_jugador>21:
        print('Perdiste')
        fin = True
    elif eleccion==3:
        fin = True
    
    if fin==True:
        
        for i in range(len(mano_IA)):
            dib_carta(mano_IA[i][0],mano_IA[i][1])
        print()
        if suma_jugador>suma_IA:
            while True:
                res = input('\nQuieres jugar otra vez? [S,N] ').upper()
                
                if res=='S' or res=='N':
                    break
                else:
                    print('ERROR. Esta no es una respuesta valida [S,N]')
    
    if res=='S':
        mano_jugador = []
        mano_IA = []
        for i in range(2):
            mano_jugador.append(dar_carta())
            mano_IA.append(dar_carta())
    elif res=='N':
        break

print('Gracias, por jugar')
        
    
    
    
    
    
















