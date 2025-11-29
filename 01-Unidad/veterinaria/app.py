from veterinaria_funciones import carga, mascotas_vet, nueva_mascota, mascota_id, gatos_cirujia
# [cod, nombM, tipo, raza, edad, sexo, atencion, vetCodigo]
veterinaria = [[1, "momi", "perro", "labrador", 9, "macho", "cirujia", 7], [2, "azul", "gato", "comun", 9, "macho", "cirujia", 2]]
#veterinaria = carga()

menu = """  --------------------------------
            1 - Listar todas las mascotas
            2 - Agregar una nueva mascota
            3 - Mostrar mascota por id
            4 - listar gatoss en cirujia
            5 - Salir
            --------------------------------"""
print(menu)

op = int(input("Ingrese una opción "))
while op != 5:
    if op == 1:
        mascotas_vet(veterinaria)
        

    elif op == 2:
        veterinaria.append(nueva_mascota())
        print(menu)
        op = int(input("Ingrese una opción "))

    elif op == 3:
        indenti = int(input("pase la indentificación de la mascota: "))
        mascota_id(veterinaria, indenti)
        print(menu)
        op = int(input("Ingrese una opción "))
    
    elif op == 4:
        gatos_cirujia(veterinaria)


    elif op < 0 or op > 5:
        print("elija una opción valida")
        print(menu)

    print(menu)
    op = int(input("Ingrese una opción "))
print("saliendo del progrma...")

