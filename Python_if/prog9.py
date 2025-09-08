#Programa 9
#Moises Guijarro Sanchez
num=int(input("ingresa un numero del 1 al 7"))
if(num>=1) and (num<=7):
    if(num==1):
        print("El dia es Lunes")
    if(num==2):
        print("El dia es Martes")
    if(num==3):
        print("El dia es Miercoles")
    if(num==4):
        print("El dia es Jueves")
    if(num==5):
        print("El dia es Viernes")
    if(num==6):
        print("El dia es Sabado")
    if(num==7):
        print("El dia es Domingo")
else:
    print("Fuera de rango")