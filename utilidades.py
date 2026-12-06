"""
Módulo de utilidades: funciones para trabajar con fechas y cadenas de texto.
"""

from datetime import datetime, timedelta
import calendar
import re


def fecha_semana_despues(fecha_str):
    """Devuelve la fecha que corresponde a una semana después."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
    resultado = fecha + timedelta(days=7)
    return resultado.strftime("%Y-%m-%d")


def fecha_mes_antes(fecha_str):
    """Devuelve la fecha de un mes antes, ajustando días inexistentes."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()

    # Calcula el año y mes anteriores, incluso si cambia el año.
    if fecha.month == 1:
        nuevo_anio = fecha.year - 1
        nuevo_mes = 12
    else:
        nuevo_anio = fecha.year
        nuevo_mes = fecha.month - 1

    # Si el día no existe en el mes anterior, usa el último día de ese mes.
    ultimo_dia = calendar.monthrange(nuevo_anio, nuevo_mes)[1]
    nuevo_dia = min(fecha.day, ultimo_dia)

    resultado = fecha.replace(
        year=nuevo_anio, month=nuevo_mes, day=nuevo_dia
    )
    return resultado.strftime("%Y-%m-%d")


def comparar_cadenas(cad1, cad2):
    """Compara longitud, igualdad exacta e igualdad sin distinguir mayúsculas."""
    misma_longitud = len(cad1) == len(cad2)
    iguales = cad1 == cad2
    iguales_sin_mayusculas = cad1.casefold() == cad2.casefold()
    return (misma_longitud, iguales, iguales_sin_mayusculas)


def contar_palabra(texto, palabra):
    """Cuenta coincidencias de la palabra completa, ignorando mayúsculas."""
    if not palabra:
        return 0
    patron = rf"\b{re.escape(palabra)}\b"
    return len(re.findall(patron, texto, flags=re.IGNORECASE))


def nombre_mayusculas(nombre):
    """Convierte un nombre completo a letras mayúsculas."""
    return nombre.upper()
