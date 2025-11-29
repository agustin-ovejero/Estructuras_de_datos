# ["nombre", años, sueldo, area de trabajo] ejemplo

menu = """
* para salir, tipe 0
cuantos empledados va a ingresar ? 
"""

def empleado():
    print(menu)
    cantidad = int(input(":: "))
    
    if cantidad == 0:
        return None


    empleados = []
    for i in cantidad:
        nombre_empleado = input("ingrese el nombre: ")
        alos = int(input("años del empleado: "))
        sueldo = float(input("cuanto cobra el empleado: "))
        area_trabajo = input("area del trabajo del empleado: ")

        empleados.append([nombre_empleado, alos, sueldo, area_trabajo])
        
    return empleados 




