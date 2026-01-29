"""
Ejemplos de Uso del Bot Asistente de Viajes
Muestra diferentes formas de utilizar el bot
"""

import sys
import json
from bot_asistente_viajes import (
    procesar_mensaje, 
    generar_json_final, 
    obtener_codigo_iata,
    asistente,
    API_KEY
)


def ejemplo_1_basico():
    """Ejemplo básico: procesar un mensaje simple"""
    print("\n" + "=" * 80)
    print("EJEMPLO 1: Uso Básico")
    print("=" * 80)
    
    mensaje = "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"
    print(f"\nMensaje: {mensaje}\n")
    
    # Procesar mensaje
    info = procesar_mensaje(mensaje)
    print("Resultado:")
    print(json.dumps(info, indent=2, ensure_ascii=False))


def ejemplo_2_con_iata():
    """Ejemplo con obtención de códigos IATA"""
    print("\n" + "=" * 80)
    print("EJEMPLO 2: Con Códigos IATA")
    print("=" * 80)
    
    mensaje = "Necesito dos billetes de Madrid a París el 20 de julio"
    print(f"\nMensaje: {mensaje}\n")
    
    # Procesar mensaje
    info = procesar_mensaje(mensaje)
    
    print("Paso 1 - Información básica:")
    print(json.dumps(info, indent=2, ensure_ascii=False))
    
    # Obtener JSON final con IATA
    json_final = generar_json_final(info, API_KEY)
    
    print("\nPaso 2 - JSON final con códigos IATA:")
    print(json.dumps(json_final, indent=2, ensure_ascii=False))


def ejemplo_3_multiples_mensajes():
    """Procesar múltiples mensajes"""
    print("\n" + "=" * 80)
    print("EJEMPLO 3: Procesamiento de Múltiples Mensajes")
    print("=" * 80)
    
    mensajes = [
        "Billete de Barcelona a Londres para el 1 de mayo",
        "Quiero viajar a Roma desde Madrid con Vueling",
        "Cinco billetes a Nueva York el 10 de diciembre",
    ]
    
    for i, mensaje in enumerate(mensajes, 1):
        print(f"\n{i}. {mensaje}")
        info = procesar_mensaje(mensaje)
        print(json.dumps(info, indent=2, ensure_ascii=False))


def ejemplo_4_obtener_iata_directo():
    """Obtener código IATA de una ciudad específica"""
    print("\n" + "=" * 80)
    print("EJEMPLO 4: Obtener Código IATA Directamente")
    print("=" * 80)
    
    ciudades = ["Madrid", "Barcelona", "París", "Londres", "Roma"]
    
    print("\nCódigos IATA de ciudades europeas:")
    print("-" * 80)
    
    for ciudad in ciudades:
        codigo = obtener_codigo_iata(ciudad, API_KEY)
        if codigo:
            print(f"{ciudad:15} → {codigo}")
        else:
            print(f"{ciudad:15} → No encontrado")


def ejemplo_5_casos_especiales():
    """Casos especiales y variaciones"""
    print("\n" + "=" * 80)
    print("EJEMPLO 5: Casos Especiales")
    print("=" * 80)
    
    casos = {
        "Sin cantidad específica": "Billete de Madrid a Sevilla",
        "Sin fecha específica": "Quiero volar a Barcelona con Iberia",
        "Solo con aerolínea": "Lufthansa de Frankfurt a Munich",
        "Números en texto": "Dos billetes a Ámsterdam el 3 de junio",
    }
    
    for descripcion, mensaje in casos.items():
        print(f"\n{descripcion}:")
        print(f"Mensaje: \"{mensaje}\"")
        info = procesar_mensaje(mensaje)
        print(json.dumps(info, indent=2, ensure_ascii=False))


def ejemplo_6_flujo_completo():
    """Simula un flujo completo del asistente"""
    print("\n" + "=" * 80)
    print("EJEMPLO 6: Flujo Completo del Asistente")
    print("=" * 80)
    
    mensaje = "Comprar cuatro billetes para el 25 de agosto con Air Europa de Valencia a Ibiza"
    
    print("\n1. RECEPCIÓN DEL MENSAJE")
    print("-" * 80)
    print(f"Usuario: {mensaje}")
    
    print("\n2. PROCESAMIENTO")
    print("-" * 80)
    info_basica = procesar_mensaje(mensaje)
    print("Información extraída:")
    print(json.dumps(info_basica, indent=2, ensure_ascii=False))
    
    print("\n3. MENSAJE DE CONFIRMACIÓN")
    print("-" * 80)
    if info_basica['destino'] and info_basica['origen']:
        fecha_str = info_basica['fecha'] if info_basica['fecha'] else "la fecha indicada"
        aerolinea_str = f"con {info_basica['aerolínea']}" if info_basica['aerolínea'] else ""
        print(f"Perfecto, comienzo la búsqueda de tu viaje a {info_basica['destino']} "
              f"desde {info_basica['origen']} para el {fecha_str} {aerolinea_str}.")
    
    print("\n4. OBTENCIÓN DE CÓDIGOS IATA")
    print("-" * 80)
    json_final = generar_json_final(info_basica, API_KEY)
    print(json.dumps(json_final, indent=2, ensure_ascii=False))
    
    print("\n5. LISTO PARA BÚSQUEDA")
    print("-" * 80)
    print("El sistema ahora puede buscar vuelos con estos parámetros.")


def menu_interactivo():
    """Menú interactivo para elegir ejemplos"""
    while True:
        print("\n" + "=" * 80)
        print("BOT ASISTENTE DE VIAJES - EJEMPLOS")
        print("=" * 80)
        print("\nSelecciona un ejemplo:")
        print("1. Ejemplo básico")
        print("2. Ejemplo con códigos IATA")
        print("3. Múltiples mensajes")
        print("4. Obtener códigos IATA directamente")
        print("5. Casos especiales")
        print("6. Flujo completo")
        print("7. Ejecutar asistente interactivo")
        print("0. Salir")
        print()
        
        opcion = input("Opción: ")
        
        if opcion == "1":
            ejemplo_1_basico()
        elif opcion == "2":
            ejemplo_2_con_iata()
        elif opcion == "3":
            ejemplo_3_multiples_mensajes()
        elif opcion == "4":
            ejemplo_4_obtener_iata_directo()
        elif opcion == "5":
            ejemplo_5_casos_especiales()
        elif opcion == "6":
            ejemplo_6_flujo_completo()
        elif opcion == "7":
            asistente()
        elif opcion == "0":
            print("\n¡Hasta luego!")
            break
        else:
            print("\nOpción no válida. Intenta de nuevo.")
        
        input("\nPresiona Enter para continuar...")


if __name__ == "__main__":
    # Si se pasa un argumento, ejecutar el ejemplo correspondiente
    if len(sys.argv) > 1:
        ejemplo = sys.argv[1]
        if ejemplo == "1":
            ejemplo_1_basico()
        elif ejemplo == "2":
            ejemplo_2_con_iata()
        elif ejemplo == "3":
            ejemplo_3_multiples_mensajes()
        elif ejemplo == "4":
            ejemplo_4_obtener_iata_directo()
        elif ejemplo == "5":
            ejemplo_5_casos_especiales()
        elif ejemplo == "6":
            ejemplo_6_flujo_completo()
        else:
            print(f"Ejemplo '{ejemplo}' no encontrado")
            print("Usa: python ejemplos.py [1-6]")
    else:
        # Si no se pasa argumento, mostrar menú interactivo
        menu_interactivo()
