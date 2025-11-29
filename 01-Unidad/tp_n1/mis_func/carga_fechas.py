
menu = """
- ingrese las el titulo
- ingrese el año
- ingrese el periodo
"""

def fechas():
    # "titulo", año, "periodo"
    las_fechas = []
    eleccion = input("si desea salir tipe 0")
    while eleccion != "0":
        print(menu)
        titulo = input("ingrese el titulo: ")
        alo = int(input("ingrese el año: "))
        periodo = input("ingrese el periodo en donde transcurre la fecha: ")

        las_fechas.append([titulo, alo, periodo])
        eleccion = input("si desea salir tipe 0")
    return las_fechas

