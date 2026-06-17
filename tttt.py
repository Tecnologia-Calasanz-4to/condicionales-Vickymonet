#PARTE A
def matriculavalida(matricula):
    if len(matricula) >= 3 and matricula[0:2].isalpha() and matricula[2:].isdigit():
        matricula= True
    else:
        matricula= False
    return matricula
def codigo_mision(matricula, anio):
    codigo= "M-" + matricula[0:2].upper() + str(anio) 
    return codigo
def energia_despegue(masa, velocidad):
    e= masa * velocidad ** 2
    return e

matricula=input("Dime tu matrícula")
print(matriculavalida(matricula))
anio=int(input("Ingresa el año"))
print(codigo_mision(matricula, anio))
masa=int(input("Ingresa la masa"))
velocidad=int(input("Ingresá la velocidad"))
print(energia_despegue(masa, velocidad))
