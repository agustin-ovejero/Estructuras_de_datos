# Mis funciones

# Los datos que me interesa son: [[cod, nombM, tipo, raza, edad, sexo, atencion, vetCodigo]]



def carga():
    datos_veterinaria = []
    cod = int(input("ingrese el codigo correspondiente de la mascota: "))
    while cod != 0:
        nombM = input("ingrese el nombre de la mascota: ")
        tipo = input("ingrese el tipo de mascota: ")
        raza = input("ingrese la raza de la mascota: ")
        edad = int(input("ingrese la edad de la mascota: "))
        sexo = input("ingrese el sexo de la mascota: ")
        atencion = input("ingrese el atención que va a recibir la mascota: ")
        vetCodigo = int(input("ingrese el codigo del veterinario que atendera la mascota: "))


        datos_veterinaria.append([cod, nombM, tipo, raza, edad, sexo, atencion, vetCodigo])
        cod = int(input("ingrese el codigo correspondiente de la mascota: "))


    return datos_veterinaria 


def mascotas_vet(data):
    for i in data:
        print(f"codigo: {i[0]} | nombre: {i[1]} | tipo: {i[2]} | raza: {i[3]} | edad: {i[4]}")

def nueva_mascota():
    cod = int(input("ingrese el codigo correspondiente de la mascota"))
    nombM = input("ingrese el nombre de la mascota: ")
    tipo = input("ingrese el tipo de mascota: ")
    raza = input("ingrese la raza de la mascota: ")
    edad = int(input("ingrese la edad de la mascota: "))
    sexo = input("ingrese el sexo de la mascota: ")
    atencion = input("ingrese el atención que va a recibir la mascota: ")
    vetCodigo = int(input("ingrese el codigo del veterinario que atendera la mascota: "))


    return [cod, nombM, tipo, raza, edad, sexo, atencion, vetCodigo]

def mascota_id(data, inde):
    for i in data:
        if i[0] == inde:
            print(i[1])
            break

def gatos_cirujia(data):

    for i in data:
        if i[2] == "gato" and i[6] == "cirujia":
            print(f"codigo: {i[0]} | nombre: {i[1]} | tipo: {i[2]} | raza: {i[3]} | edad: {i[4]}")


