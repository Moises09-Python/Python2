#Programa 1
#Moises Guijarro Sanchez
precio=float(input("Ingresa el precio del boleto"))
edad=int(input("Ingresa tu edad"))
if(edad>=1) and (edad<=12):
    desc=(precio/100)*50
if(edad>=13) and (edad<=17):
    desc=(precio/100)*30
if(edad>=18) and (edad<=59):
    desc=(precio/100)*20
if(edad>=60):
    desc=(precio/100)*100
total=precio-desc
print("El precio con descuento es:",total)