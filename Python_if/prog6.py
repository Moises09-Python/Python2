#Programa 6
#Moises Guijarro Sanchez
num=float(input("Ingresa un numero"))
eon=num%1
if(num==0):
    print("El numero es 0")
if(eon==0):
    print("El numero es entero")
else:
    print("El numero es decimal")