# Importa tus módulos aquí
from models.libro import Libro
from utils.operaciones import mostrar_disponibles
from data.biblioteca import libros
from utils.operaciones import buscar_por_paginas
from utils.operaciones import contar_libros
from utils.operaciones import promedio_paginas
from utils.operaciones import agregar_categoria
from data.biblioteca import categorias
continuar = "s"

while continuar == "s":
    print("\n=== BIBLIOTECA ===")
    print("1. Ver libros disponibles")
    print("2. Buscar libros cortos (menos de 400 páginas)")
    print("3. Ver estadísticas")
    print("4. Agregar categoría")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        # Llama a mostrar_disponibles()
        mostrar_disponibles(libros)
        pass
    elif opcion == "2":
        # Llama a buscar_por_paginas()
        buscar_por_paginas(libros, 400)
        pass
    elif opcion == "3":
        # Llama contar_libros()
        # Llama promedio_paginas()
        print("cantidad de libros:", contar_libros(libros))
        print("Promedio de paginas:", promedio_paginas(libros))
        
        pass
    # ... completa las demás opciones
    elif opcion == '4':
        agregar_categoria(categorias,"anime")
        pass
    elif opcion == '5':
        continuar="n"
        print("Programa terminado.... Ing Yoenmy")
        input("Gracias..")
        pass
