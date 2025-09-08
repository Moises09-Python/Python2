#Programa 8
#Moises Guijarro Sanchez
tut=int(input("Ingresa turnos trabajados"))
tupag=float(input("Ingresa cuanto te pagan el turno"))
turex=input("Trabajaste turnos extra?")
stotal=tut*tupag
if(turex=="Si"):
    canttex=int(input("Ingresa la cantidad de turnos extra"))
    pagtex=int(input("Ingresa cuanto te pagan el turno extra"))
    exstotal=canttex*pagtex
    total=stotal+exstotal
    print("Tu paga es",total)
else:
    print("Tu paga es",stotal)