# Proyecto de utilidades en Python

## Descripción
Este proyecto contiene un módulo llamado `utilidades.py` con funciones para
manipular fechas y cadenas de texto, y un programa principal (`main.py`) que
importa el módulo y permite probar sus funciones.

## Estructura
```text
proyecto_utilidades/
├── utilidades.py
├── main.py
└── README.md
```

## Requisitos
- Python 3.8 o una versión posterior.
- No requiere instalar paquetes externos.

## Cómo ejecutar
1. Guarda los tres archivos en la misma carpeta.
2. Abre una terminal en esa carpeta.
3. Ejecuta:

```bash
python main.py
```

## Funciones incluidas
- `fecha_semana_despues(fecha_str)`: suma siete días a una fecha `AAAA-MM-DD`.
- `fecha_mes_antes(fecha_str)`: resta un mes y ajusta el día al último día
  disponible cuando el mes anterior es más corto.
- `comparar_cadenas(cad1, cad2)`: devuelve una tupla con tres valores booleanos:
  misma longitud, igualdad exacta e igualdad sin distinguir mayúsculas.
- `contar_palabra(texto, palabra)`: cuenta apariciones de la palabra completa,
  sin distinguir mayúsculas y minúsculas.
- `nombre_mayusculas(nombre)`: convierte el nombre completo a mayúsculas.

## Finalizar
El programa se repite hasta que el usuario escriba `salir` en una solicitud.
