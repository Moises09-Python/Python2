#Programa 7
#Moises Guijarro Sanchez
cost=float(input("Costo del articulo"))
cant=int(input("Cantidad de articulos comprados"))
stotal=cant*cost
if(stotal>500):
    desc=(stotal/100)*20
    total=stotal-desc
    print("El total con descuento es",total)
else:
    desc=(stotal/100)*10
    total=stotal-desc
    print("El total con descuento es", total)