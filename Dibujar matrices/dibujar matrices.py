from IPython.display import display, HTML
import numpy as np

#-------------------------------------------------
n = 7

matriz = np.full((n, n), " ", dtype="U1")

for fila in range(n):
    for columna in range(n):
        matriz[fila, columna] = "*"

# Mostrar la figura
for fila in matriz:
  print("".join(fila))
#--------------------------------------------------
print()
#--------------------------------------------------
matriz = np.full((n,n), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if fila==0 or fila==n-1 or columna ==0 or columna==n-1:
            matriz[fila,columna] = '*'

for fila in matriz:
    print(''.join(fila))
#--------------------------------------------------
print()
#--------------------------------------------------
matriz = np.full((n,n), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if columna <= fila:
            matriz[fila,columna] = '*'

for fila in matriz:
    print(''.join(fila))
#--------------------------------------------------
print()
#--------------------------------------------------
matriz = np.full((n,n), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if columna <= fila:
            if columna==0 or columna==fila or fila==n-1:
                matriz[fila,columna] = '*'

for fila in matriz:
    print(''.join(fila))
#--------------------------------------------------
print()
#--------------------------------------------------
matriz = np.full((n,n*2-1), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if fila>=columna:
            matriz[fila,((n-1)-columna)] = '*'
        if fila>=columna:
            matriz[fila,((n-1)+columna)] = '*'


for fila in matriz:
    print(''.join(fila))
#---------------------------------------------------
print()
#---------------------------------------------------
matriz = np.full((n,n*2-1), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if fila==columna:
            matriz[fila,((n-1)-columna)] = '*'
        if fila==columna:
            matriz[fila,((n-1)+columna)] = '*'
        if fila==n-1:
            matriz[fila,columna]='*'
            matriz[fila,(n-1)+columna]='*'


for fila in matriz:
    print(''.join(fila))
#--------------------------------------------------
print()
#--------------------------------------------------
matriz = np.full((n,n*2-1), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if fila==0:
            matriz[fila,columna]='*'
            matriz[fila,(n-1)+columna]='*'
        if fila==columna:
            matriz[fila,columna] = '*'
            matriz[fila,-columna-1] = '*'


for fila in matriz:
    print(''.join(fila))
#---------------------------------------------------
print()
#---------------------------------------------------
matriz = np.full((n*2-1,n*2-1), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if fila>=columna:
            matriz[(n-1)-fila,(n-1)-columna] = '*'
            matriz[(n-1)-fila,(n-1)+columna] = '*'
            matriz[(n-1)+fila,(n-1)-columna] = '*'
            matriz[(n-1)+fila,(n-1)+columna] = '*'
            

        


for fila in matriz:
    print(''.join(fila))
#---------------------------------------------------
print()
#---------------------------------------------------
matriz = np.full((n*2-1,n*2-1), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if fila==columna:
            matriz[(n-1)-fila,(n-1)-columna] = '*'
            matriz[(n-1)-fila,(n-1)+columna] = '*'
            matriz[(n-1)+fila,(n-1)-columna] = '*'
            matriz[(n-1)+fila,(n-1)+columna] = '*'
        if fila==0:
            matriz[fila,columna] = '*'
            matriz[fila,-columna-1] = '*'
        if fila==n-1:
            matriz[1+fila*2-1,columna] = '*'
            matriz[1+fila*2-1,-columna-1] = '*'
            
for fila in matriz:
    print(''.join(fila))
#---------------------------------------------------
print()
#---------------------------------------------------
matriz = np.full((n*2-1,n*2-1), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if fila>=columna:
            matriz[fila,(n-1)-columna] = '*'
            matriz[fila,(n-1)+columna] = '*'
            matriz[-fila-1,n-1+columna] = '*'
            matriz[-fila-1,n-1-columna] = '*'

            
for fila in matriz:
    print(''.join(fila))
#---------------------------------------------------
print()
#---------------------------------------------------
matriz = np.full((n*2-1,n*2-1), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if fila==columna:
            matriz[fila,(n-1)-columna] = '*'
            matriz[fila,(n-1)+columna] = '*'
            matriz[-fila-1,n-1+columna] = '*'
            matriz[-fila-1,n-1-columna] = '*'

            
for fila in matriz:
    print(''.join(fila))
#---------------------------------------------------
print()
#---------------------------------------------------
n = 16

matriz = np.full((n*2-1,n*2-1), ' ' ,dtype='U1')

for fila in range(n):
    for columna in range(n):
        if fila==columna:
            matriz[n-1-fila,columna] = '*'
            matriz[n-1-fila,-1-columna] = '*'
        matriz[n,columna] = '*'
        matriz[n,-columna] = '*'
        if fila!=0:
            matriz[-fila,3] = '*'
            matriz[-fila,-3] = '*'
        if columna>=3 and fila==1:
            matriz[-fila,columna] = '*'
            matriz[-fila,-columna] = '*'
        if fila<=8:
            matriz[-fila-1,-6*2] = '*'
            matriz[-fila-1,6*2] = '*'
        if fila==9 and columna>6*2:
            matriz[-fila,columna] = '*'
            matriz[-fila,-columna] = '*'
        
            
            

            
for fila in matriz:
    print(''.join(fila))





