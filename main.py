"""
Programa principal del proyecto de utilidades.
Ejecuta las funciones del módulo utilidades hasta que el usuario escriba salir.
"""

import utilidades


def ejecutar_programa():
    print("=== PROGRAMA DE UTILIDADES EN PYTHON ===")
    print('Escribe "salir" en cualquier solicitud para terminar.\n')

    while True:
        fecha = input("Ingresa una fecha (AAAA-MM-DD): ").strip()
        if fecha.lower() == "salir":
            break

        try:
            print("Una semana después:", utilidades.fecha_semana_despues(fecha))
            print("Un mes antes:      ", utilidades.fecha_mes_antes(fecha))
        except ValueError:
            print("Fecha no válida. Usa el formato AAAA-MM-DD.\n")
            continue

        cad1 = input("\nIngresa la primera cadena: ")
        if cad1.lower() == "salir":
            break

        cad2 = input("Ingresa la segunda cadena: ")
        if cad2.lower() == "salir":
            break

        misma_longitud, iguales, iguales_sin_mayusculas = (
            utilidades.comparar_cadenas(cad1, cad2)
        )
        print("\nComparación de cadenas:")
        print("Tienen la misma longitud:", misma_longitud)
        print("Son exactamente iguales:", iguales)
        print("Iguales ignorando mayúsculas:", iguales_sin_mayusculas)

        texto = input("\nIngresa un texto: ")
        if texto.lower() == "salir":
            break

        palabra = input("¿Qué palabra deseas contar?: ")
        if palabra.lower() == "salir":
            break
        print(
            f'La palabra "{palabra}" aparece '
            f'{utilidades.contar_palabra(texto, palabra)} vez/veces.'
        )

        nombre = input("\nIngresa un nombre completo: ")
        if nombre.lower() == "salir":
            break
        print("Nombre en mayúsculas:", utilidades.nombre_mayusculas(nombre))

        print("\n" + "-" * 48)
        print('Iniciando una nueva consulta. Escribe "salir" para terminar.\n')

    print("\nPrograma finalizado. ¡Gracias por utilizarlo!")


if __name__ == "__main__":
    ejecutar_programa()
