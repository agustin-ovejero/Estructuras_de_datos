# carga de datos

def carga():
    # datos de interes: nombre, apellido, fecha de inscripción, patente
    total = int(input("cuantos datos va a ingresar: "))

    patentes = []

    for i in range(total):
        nombre = input("ingrese el nombre: ")
        apellido = input("ingrese el apellido: ")
        inscripicion_dia = int(input("ingrese la fecha: "))
        patente = input("ingrese la patente: ")

        patentes.append([nombre, apellido, inscripicion_dia, patente])

    return patentes




