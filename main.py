from funciones import *

perfumes = cargar_datos()

while True:

    print("\n" + "=" * 45)
    print("         GESTOR DE PERFUMES")
    print("=" * 45)

    print("1 - Agregar perfume")
    print("2 - Buscar perfume")
    print("3 - Modificar perfume")
    print("4 - Mostrar todos")
    print("5 - Eliminar perfume")
    print("6 - Estadísticas")
    print("7 - Guardar y salir")

    opcion = input("\nSeleccione una opción: ")

    if opcion == "7":
        guardar_datos(perfumes)
        print("\nDatos guardados correctamente.")
        print("¡Hasta luego!")
        break

    else:
        print("\n(Esta opción todavía no está implementada.)")