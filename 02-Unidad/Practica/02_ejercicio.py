
#from Mis-Funciones import carga_empleados

def aplicar_aumento(mis_datos, aumento):
    for i in mis_datos:
        sueldo_anterior = i[2]
        i[2] = (((aumento/100) * i[2]) + i[2])
        print(f"el empleado {i[0]} su sueldo anterior era {sueldo_anterior} ahora es {i[2]}")


aplicar_aumento([["agus", 21, 245.0,"limpidador"]], 15)
