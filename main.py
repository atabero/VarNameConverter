#!/usr/bin/env python3
# ───────────────────────────────────────────────────────────
# 🔧 Transformador de nombres de variables
# Autor: https://github.com/atabero
# Descripción: herramienta CLI para convertir variables entre
# formatos como camelCase, PascalCase, snake_case, dot.separated,
# kebab-case y más. Ideal para trabajar con .properties, JSON, YAML...
# ───────────────────────────────────────────────────────────

import re
import sys

MENU_EXPLICACION = """
Opciones de transformación:
'C' -> Convertir a camelCase
'P' -> Convertir a PascalCase
'.' -> Separar por puntos
'E' -> Separar por espacios
'_' -> Convertir a snake_case
'-' -> Convertir a kebab-case
'S' -> Salir de la aplicación
"""

def analizar_formato(texto: str):
    if len(texto) <= 1:
        return None

    palabras_espacio = texto.split()
    if len(palabras_espacio) > 1:
        return {
            "valor_original": texto,
            "formato_detectado": "Separado por espacios",
            "palabras": palabras_espacio
        }

    palabras_punto = texto.split('.')
    if len(palabras_punto) > 1:
        return {
            "valor_original": texto,
            "formato_detectado": "Separado por puntos",
            "palabras": palabras_punto
        }

    palabras_snake = texto.split('_')
    if len(palabras_snake) > 1:
        return {
            "valor_original": texto,
            "formato_detectado": "Snake case",
            "palabras": palabras_snake
        }

    palabras_kebab = texto.split('-')
    if len(palabras_kebab) > 1:
        return {
            "valor_original": texto,
            "formato_detectado": "Kebab case",
            "palabras": palabras_kebab
        }

    palabras_camel = re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])", texto)
    if len(palabras_camel) > 1:
        primera_palabra = palabras_camel[0]
        if primera_palabra and primera_palabra[0].isupper():
            formato_detectado = "PascalCase"
        else:
            formato_detectado = "CamelCase"

        return {
            "valor_original": texto,
            "formato_detectado": formato_detectado,
            "palabras": palabras_camel,
        }

    return {
        "valor_original": texto,
        "formato_detectado": "Sin separaciones detectadas",
        "palabras": None
    }

def procesar_texto(texto: str):
    resultado = analizar_formato(texto)
    if not resultado or not resultado["palabras"]:
        print("⚠️  No se pudo procesar la variable enviada.\n")
        return None
    return resultado

def convertir_a_camel_case(texto: str):
    datos = procesar_texto(texto)
    if not datos:
        return
    palabras = datos["palabras"]
    resultado = palabras[0].lower() + ''.join(p.capitalize() for p in palabras[1:])
    mostrar_resultado(datos["valor_original"], datos["formato_detectado"], "CamelCase", resultado)

def convertir_a_pascal_case(texto: str):
    datos = procesar_texto(texto)
    if not datos:
        return
    resultado = ''.join(p.capitalize() for p in datos["palabras"])
    mostrar_resultado(datos["valor_original"], datos["formato_detectado"], "PascalCase", resultado)

def convertir_a_espacios(texto: str):
    datos = procesar_texto(texto)
    if not datos:
        return
    resultado = ' '.join(datos["palabras"])
    mostrar_resultado(datos["valor_original"], datos["formato_detectado"], "Separado por espacios", resultado)

def convertir_a_puntos(texto: str):
    datos = procesar_texto(texto)
    if not datos:
        return
    resultado = '.'.join(p.lower() for p in datos["palabras"])
    mostrar_resultado(datos["valor_original"], datos["formato_detectado"], "Separado por puntos", resultado)

def convertir_a_snake_case(texto: str):
    datos = procesar_texto(texto)
    if not datos:
        return
    resultado = '_'.join(p.lower() for p in datos["palabras"])
    mostrar_resultado(datos["valor_original"], datos["formato_detectado"], "Snake case", resultado)

def convertir_a_kebab_case(texto: str):
    datos = procesar_texto(texto)
    if not datos:
        return
    resultado = '-'.join(p.lower() for p in datos["palabras"])
    mostrar_resultado(datos["valor_original"], datos["formato_detectado"], "Kebab case", resultado)

def mostrar_resultado(valor_original, formato_detectado, conversion, resultado):
    print(f"📥 Valor original: {valor_original}")
    print(f"🔍 Formato detectado: {formato_detectado}")
    print(f"🔁 Conversión realizada: {conversion}")
    print(f"📤 Resultado final: {resultado}\n")

def salir():
    print("\n👋 Gracias por usar VarNameConverter. ¡Hasta luego!")
    sys.exit()

def bienvenida():
    print("─────────────────────────────────────────────")
    print("🔧 Bienvenido a VarNameConverter")
    print("Herramienta CLI para transformar nombres de variables")
    print("─────────────────────────────────────────────\n")

def menu():
    bienvenida()
    while True:
        entrada = input("📝 Introduce la variable que deseas transformar: ").strip()
        if not entrada:
            print("⚠️  Debes ingresar una variable válida.\n")
            continue
        if not re.match(r'^[\w\s.\-_]+$', entrada):
            print("⚠️  Entrada no válida. Usa solo letras, números, espacios o separadores comunes.\n")
            continue

        print(MENU_EXPLICACION)
        opcion = input("➡️  Selecciona una opción: ").strip().upper()
        print()

        match opcion:
            case "C":
                convertir_a_camel_case(entrada)
            case "P":
                convertir_a_pascal_case(entrada)
            case "E":
                convertir_a_espacios(entrada)
            case ".":
                convertir_a_puntos(entrada)
            case "_":
                convertir_a_snake_case(entrada)
            case "-":
                convertir_a_kebab_case(entrada)
            case "S":
                salir()
            case _:
                print("❌ Opción no válida. Intenta de nuevo.\n")

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        salir()

# 📌 Más herramientas y proyectos en: https://github.com/atabero
