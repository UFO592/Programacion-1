#Obtener los primeros 10 caracteres de la CURP
#EMILIO ALBERTO GARCIA IBARRA


#INICIO NOMBRES
    #INICIO NOMBRE1
error=False
while True:
    nombre1 = str(input('escribe tu primer nombre * ')).upper()

    if nombre1=='':
        print('ERROR. NOMBRE VACIO.')
        error=True
        
    for letra in nombre1:
        if letra in '0123456789!@#$%^&*()_+-=<>?:"{}|,/;[]\'`~':
            print('ERROR. NO SE PERMITEN NuMEROS Y CARACTERES ESCPECIALES.')
            error=True
            break
    
    if error==False:
        break
    
    error=False
    #FIN NOMBRE1

    #INICIO NOMBRE2
while True:
    nombre2 = str(input('escribe tu segundo nombre * ')).upper()
        
    for letra in nombre2:
        if letra in '0123456789!@#$%^&*()_+-=<>?:"{}|,/;[]\'`~':
            print('ERROR. NO SE PERMITEN NUMEROS Y CARACTERES ESCPECIALES.')
            error=True
            break
    
    if error==False:
        break
    
    error=False
    #FIN NOMBRE2

    #INICIO APELLIDO1
while True:
    apellido1 = str(input('escribe tu primer apellido * ')).upper()

    if apellido1=='':
        print('ERROR. NOMBRE VACIO.')
        error=True
        
    for letra in apellido1:
        if letra in '0123456789!@#$%^&*()_+-=<>?:"{}|,/;[]\'`~':
            print('ERROR. NO SE PERMITEN NUMEROS Y CARACTERES ESCPECIALES.')
            error=True
            break
    
    if error==False:
        break
    
    error=False
    #FIN APELLIDO1


    #INICIO APELLIDO2
while True:
    apellido2 = str(input('escribe tu segundo apellido* ')).upper()
        
    for letra in apellido2:
        if letra in '0123456789!@#$%^&*()_+-=<>?:"{}|,/;[]\'`~':
            print('ERROR. NO SE PERMITEN NUMEROS Y CARACTERES ESCPECIALES.')
            error=True
            break
    
    if error==False:
        break
    
    error=False
    #FIN APELLIDO2
#FIN NOMBRES

#INICIO FECHA DE NACIMIENTO
    #INICIO YEAR
year = int(input('En que año naciste? [1900,2026] = '))
while year <1900 or year>2026:
    print('ERROR. Este no es un año valido')
    year = int(input('En que año naciste? [1900,2026] = '))
    #FIN YEAR

    #INICIO MES
mes = int(input('En que mes naciste? [1,12] = '))
while mes<1 or mes>12:
    print('ERROR. Este no es un valor valido para el mes.')
    mes = int(input('En que mes naciste? [1,12] = '))
    #FIN MES
    
    #INICIO DIA
match mes:
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        num_dias=31
    case 2:
        if (year%4==0 and year%100!=0) or year%400==0:
            num_dias=29
        else:
            num_dias=28
    case 4 | 6 | 9 | 11:
        num_dias=30

while True:
    dia = int(input(f'En que dia del mes naciste? [1,{num_dias}] = '))
    
    if dia>=1 and dia<=num_dias:
        break
    
    print(f'ERROR. Este no es un valor valido. tiene que estar en el rango de [1,{num_dias}]')
    #FIN DIA
#FIN FECHA DE NACIMIENTO


while True:
    sexo = str(input('Cual es tu sexo [H,M] * '))
    sexo = sexo.upper()
    if sexo=='H' or sexo=='M':
        break
    
    print('Esta no es una opcion valida. [H,M]')

#ESTADO DE NACIMIENTO
print('selecciona el numero de tu estado')
print(f'{"1)Aguascalientes":20}',end='\t')
print(f'{"2)Baja California":20}',end='\t')
print(f'{"3)Baja California Sur":20}',end='\t')
print('4)Campeche')
print(f'{"5)Chiapas":20}',end='\t')
print(f'{"6)Chihuahua":20}',end='\t')
print(f'{"7)Ciudad de México":20}',end='\t')
print('8)Coahuila')
print(f'{"9)Colima":20}',end='\t')
print(f'{"10)Durango":20}',end='\t')
print(f'{"11)Guanajuato":20}',end='\t')
print('12)Guerrero')
print(f'{"13)Hidalgo":20}',end='\t')
print(f'{"14)Jalisco":20}',end='\t')
print(f'{"15)México":20}',end='\t')
print('16)Michoacán')
print(f'{"17)Morelos":20}',end='\t')
print(f'{"18)Nayarit":20}',end='\t')
print(f'{"19)Nuevo León":20}',end='\t')
print('20)Oaxaca')
print(f'{"21)Puebla":20}',end='\t')
print(f'{"22)Queretáro":20}',end='\t')
print(f'{"23)Quintana Roo":20}',end='\t')
print('24)San Luis Potosí')
print(f'{"25)Sinaloa":20}',end='\t')
print(f'{"26)Sonora":20}',end='\t')
print(f'{"27)Tabasco":20}',end='\t')
print('28)Tamaulipas')
print(f'{"29)Tlaxcala":20}',end='\t')
print(f'{"30)Veracruz":20}',end='\t')
print(f'{"31)Yucatán":20}',end='\t')
print('32)Zacatecas')
print('33)Nacido en el extranjero')
print()

while True:
    op_estado = int(input('Selecciona el estado por su numero * '))
    
    if op_estado>=1 and op_estado<=31:
        break
    
    print('ERROR. Esta no es una opcion valida [1,31]')

estado = str
match op_estado:
    case 1:
        estado = 'AS'
    case 2:
        estado = 'BC'
    case 3:
        estado = 'BS'
    case 4:
        estado = 'CC'
    case 5:
        estado = 'CS'
    case 6:
        estado = 'CH'
    case 7:
        estado = 'DF'
    case 8:
        estado = 'CL'
    case 9:
        estado = 'CM'
    case 10:
        estado = 'DG'
    case 11:
        estado = 'GT'
    case 12:
        estado = 'GR'
    case 13:
        estado = 'HG'
    case 14:
        estado = 'JC'
    case 15:
        estado = 'MC'
    case 16:
        estado = 'MN'
    case 17:
        estado = 'MS'
    case 18:
        estado = 'NT'
    case 19:
        estado = 'NL'
    case 20:
        estado = 'OC'
    case 21:
        estado = 'PL'
    case 22:
        estado = 'QO'
    case 23:
        estado = 'QR'
    case 24:
        estado = 'SP'
    case 25:
        estado = 'SL'
    case 26:
        estado = 'SR'
    case 27:
        estado = 'TC'
    case 28:
        estado = 'TS'
    case 29:
        estado = 'TL'
    case 30:
        estado = 'VZ'
    case 31:
        estado = 'YN'
    case 32:
        estado = 'ZS'
    case 33:
        estado = 'NE'
#FIN ESTADO DE NACIMIENTO

#INICIO POSICIONES 14-16
    #INICIO POSICION 14
c = 1
hay_con = False
while c < len(apellido1):
    if apellido1[c] in 'QWRTYPSDFGHJKLZXCVBNM':
        hay_con = True
        break
    c += 1
    
    if c==len(apellido1):
        break

p14 = ''
if hay_con==False:
    p14 = 'X'
elif apellido1[c]=='Ñ':
    p14 = 'X'
else:
    p14 = apellido1[c]
    #FIN POSICION 14

    #INICIO POSICION 15
c = 1
hay_con = False
if len(apellido2)!=0:
    while c < len(apellido2):
        if apellido2[c] in 'QWRTYPSDFGHJKLZXCVBNM':
            hay_con = True
            break
        c += 1
    
        if c==len(apellido2):
            break

    p15 = ''
    if hay_con==False:
        p15 = 'X'
    elif apellido2[c]=='Ñ':
        p15 = 'X'
    else:
        p15 = apellido2[c]

if len(apellido2)==0:
    p15 = 'X'
    #FIN POSICION 15

    #INICIO POSICION 16
c = 1
hay_con = False

while c < len(nombre1):
            if nombre1[c] in 'QWRTYPSDFGHJKLZXCVBNM':
                hay_con = True
                p16 = nombre1[c]
                break
            c += 1
            
            if c==len(nombre1):
                break

c = 1
if nombre1=='MARIA' or nombre1=='MA.' or nombre1=='MA' or nombre1=='JOSE' or nombre1=='J.' or nombre1=='J':
    if len(nombre2)!=0:
        while c < len(nombre2):
            if nombre2[c] in 'QWRTYPSDFGHJKLZXCVBNM':
                hay_con = True
                p16 = nombre2[c]
                break
            c += 1
            
            if c==len(nombre2):
                break

if hay_con==False:
    p16 = 'X'

    #FIN POSICCION 16
#FIN POSICIONES 14-16

#CONDICONES ESPECIALES
c = 1
hay_vocal = False
while c < len(apellido1):
    if apellido1[c] in 'AEIOU':
        hay_vocal = True
        break
    c += 1
    
    if c==len(apellido1):
        break

vo = ''
if hay_vocal==False:
    vo = 'X'
else:
    vo = apellido1[c]
    
    
if apellido1[0]=='Ñ':
    ap1 = 'X' + vo
else:
    ap1 = apellido1[0] + vo

if len(apellido2)!=0:
    if apellido2[0]=='Ñ':
        ap2 = 'X'
    else:
        ap2 = apellido2[0]

nom = nombre1[0]
if nombre1=='MARIA' or nombre1=='MA.' or nombre1=='MA' or nombre1=='JOSE' or nombre1=='J.' or nombre1=='J':
    if len(nombre2)!=0:
        nom = nombre2[0]

if nom == 'Ñ':
    nom ='X'

curp_p1 = ap1 + ap2 + nom

if curp_p1=='BUEI':
    curp_p1= 'BXEI'
elif curp_p1=='BUEY':
    curp_p1= 'BXEY'
elif curp_p1=='CACA':
    curp_p1= 'CXCA'
elif curp_p1=='CACO':
    curp_p1= 'CXCO'
elif curp_p1=='CAGA':
    curp_p1= 'CXGO'
elif curp_p1=='CAGO':
    curp_p1= 'CXGO'
elif curp_p1=='CAKA':
    curp_p1= 'CXKA'
elif curp_p1=='CAKO':
    curp_p1= 'CXKO'
elif curp_p1=='COGE':
    curp_p1= 'CXGE'
elif curp_p1=='COJA':
    curp_p1= 'CXJA'
elif curp_p1=='COJE':
    curp_p1= 'CXJE'
elif curp_p1=='COJI':
    curp_p1= 'CXJI'
elif curp_p1=='COJO':
    curp_p1= 'CXJO'
elif curp_p1=='CULO':
    curp_p1= 'CXLO'
elif curp_p1=='FETO':
    curp_p1= 'FXTO'
elif curp_p1=='GUEY':
    curp_p1= 'GXEY'
elif curp_p1=='JOTO':
    curp_p1= 'JXTO'
elif curp_p1=='KACA':
    curp_p1= 'KXCA'
elif curp_p1=='KACO':
    curp_p1= 'KXCO'
elif curp_p1=='KAGA':
    curp_p1= 'KXGA'
elif curp_p1=='KAGO':
    curp_p1= 'KXGO'
elif curp_p1=='KOGE':
    curp_p1= 'KXGE'
elif curp_p1=='KOJO':
    curp_p1= 'KXJO'
elif curp_p1=='KAKA':
    curp_p1= 'KXKA'
elif curp_p1=='KULO':
    curp_p1= 'KXLO'
elif curp_p1=='LOCA':
    curp_p1= 'LXCA'
elif curp_p1=='MAME':
    curp_p1= 'MXME'
elif curp_p1=='MAMO':
    curp_p1= 'MXMO'
elif curp_p1=='MEAR':
    curp_p1= 'MXAR'
elif curp_p1=='MEAS':
    curp_p1= 'MXAS'
elif curp_p1=='MEON':
    curp_p1= 'MXON'
elif curp_p1=='MION':
    curp_p1= 'MXON'
elif curp_p1=='MOCO':
    curp_p1= 'MXCO'
elif curp_p1=='MULA':
    curp_p1= 'MXLA'
elif curp_p1=='PEDA':
    curp_p1= 'PXDA'
elif curp_p1=='PEDO':
    curp_p1= 'PXDO'
elif curp_p1=='PENE':
    curp_p1= 'PXNE'
elif curp_p1=='PUTA':
    curp_p1= 'PXTA'
elif curp_p1=='PUTO':
    curp_p1= 'PXTO'
elif curp_p1=='QULO':
    curp_p1= 'QXLO'
elif curp_p1=='RATA':
    curp_p1= 'RXTA'
elif curp_p1=='RUIN':
    curp_p1= 'RXIN'

#FIN CONDICIONALES


caracts_year = str(year)[2:]
caracts_mes = str(mes).zfill(2)
caracts_dia = str(dia).zfill(2)

CURP = curp_p1 + caracts_year + caracts_mes + caracts_dia + sexo + estado + p14 + p15 + p16
CURP = CURP.upper()
print(CURP)



