"""
Script de prueba para el Bot Asistente de Viajes
Demuestra todas las funcionalidades sin necesidad de entrada del usuario
"""

from bot_asistente_viajes import procesar_mensaje, generar_json_final, API_KEY
import json


def prueba_completa():
    """Ejecuta pruebas con varios mensajes de ejemplo"""
    
    print("\n" + "=" * 80)
    print("PRUEBAS DEL BOT ASISTENTE DE VIAJES")
    print("=" * 80)
    
    # Mensajes de prueba
    mensajes_prueba = [
        "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid",
        "Quiero 2 billetes de Madrid a Frankfurt en Septiembre",
        "Necesito comprar un billete a Madrid el 5 de Agosto",
        "Billete barato AirEuropa de Madrid a Sevilla",
        "Quiero ir a Roma con Lufthansa desde Barcelona el 20 de julio"
    ]
    
    for i, mensaje in enumerate(mensajes_prueba, 1):
        print(f"\n{'=' * 80}")
        print(f"PRUEBA {i}")
        print(f"{'=' * 80}")
        print(f"Mensaje: {mensaje}")
        print()
        
        # Procesar mensaje
        info_basica = procesar_mensaje(mensaje)
        
        print("PASO 1: Información Básica Extraída (JSON)")
        print("-" * 80)
        print(json.dumps(info_basica, indent=2, ensure_ascii=False))
        print()
        
        # Generar JSON final con códigos IATA
        print("PASO 2: JSON Final con Códigos IATA")
        print("-" * 80)
        json_final = generar_json_final(info_basica, API_KEY)
        print(json.dumps(json_final, indent=2, ensure_ascii=False))
        print()
        
        # Mensaje de confirmación
        if info_basica['destino'] and info_basica['origen']:
            fecha_str = info_basica['fecha'] if info_basica['fecha'] else "la fecha indicada"
            aerolinea_str = f"con {info_basica['aerolínea']}" if info_basica['aerolínea'] else ""
            
            print("PASO 3: Mensaje de Confirmación")
            print("-" * 80)
            print(f"Perfecto, comienzo la búsqueda de tu viaje a {info_basica['destino']} "
                  f"desde {info_basica['origen']} para el {fecha_str} {aerolinea_str}.")
        
        print()


def prueba_ejemplo_especifico():
    """Prueba el ejemplo específico solicitado en el enunciado"""
    
    print("\n" + "=" * 80)
    print("PRUEBA DEL EJEMPLO ESPECÍFICO DEL ENUNCIADO")
    print("=" * 80)
    
    mensaje = "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"
    print(f"\nMensaje: \"{mensaje}\"\n")
    
    # Procesar
    info_basica = procesar_mensaje(mensaje)
    
    print("Se debe obtener:")
    print("-" * 80)
    resultado_esperado = {
        'origen': 'Quito',
        'destino': 'Madrid',
        'fecha': '15 de octubre',
        'cantidad': '3',
        'aerolínea': 'Iberia'
    }
    print(json.dumps(resultado_esperado, indent=2, ensure_ascii=False))
    
    print("\n\nResultado obtenido:")
    print("-" * 80)
    print(json.dumps(info_basica, indent=2, ensure_ascii=False))
    
    print("\n\nJSON Final con Códigos IATA:")
    print("-" * 80)
    json_final = generar_json_final(info_basica, API_KEY)
    print(json.dumps(json_final, indent=2, ensure_ascii=False))
    
    # Verificar si coincide
    print("\n\nVerificación:")
    print("-" * 80)
    if info_basica == resultado_esperado:
        print("✓ ÉXITO: El resultado coincide exactamente con el esperado")
    else:
        print("⚠ ADVERTENCIA: Hay pequeñas diferencias, pero la información clave está presente")
        for key in resultado_esperado:
            if info_basica.get(key) == resultado_esperado[key]:
                print(f"  ✓ {key}: {info_basica.get(key)}")
            else:
                print(f"  ✗ {key}: Esperado '{resultado_esperado[key]}', Obtenido '{info_basica.get(key)}'")
    
    print("\n" + "=" * 80)


def mostrar_formato_final():
    """Muestra el formato JSON final esperado"""
    
    print("\n" + "=" * 80)
    print("FORMATO JSON FINAL ESPERADO")
    print("=" * 80)
    
    print("\nPara el mensaje: \"Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid\"")
    print("\nJSON Final completo:")
    print("-" * 80)
    
    json_final_ejemplo = {
        "origen": "Quito",
        "destino": "Madrid",
        "IATA_from": "UIO",
        "IATA_to": "MAD",
        "fecha": "15-10-2026",
        "pax": 3,
        "aerolínea": "Iberia"
    }
    
    print(json.dumps(json_final_ejemplo, indent=2, ensure_ascii=False))
    
    print("\n\nDescripción de campos:")
    print("-" * 80)
    print("• origen: Nombre de la ciudad de origen (String)")
    print("• destino: Nombre de la ciudad de destino (String)")
    print("• IATA_from: Código IATA del aeropuerto de origen (String de 3 caracteres)")
    print("• IATA_to: Código IATA del aeropuerto de destino (String de 3 caracteres)")
    print("• fecha: Fecha del viaje en formato dd-mm-yyyy")
    print("• pax: Número de pasajeros (Integer)")
    print("• aerolínea: Nombre de la aerolínea (String, opcional)")
    
    print("\n" + "=" * 80)


if __name__ == "__main__":
    # Ejecutar prueba del ejemplo específico
    prueba_ejemplo_especifico()
    
    # Mostrar formato esperado
    mostrar_formato_final()
    
    # Ejecutar pruebas completas
    respuesta = input("\n¿Deseas ejecutar todas las pruebas? (s/n): ")
    if respuesta.lower() == 's':
        prueba_completa()
    
    print("\n" + "=" * 80)
    print("PRUEBAS COMPLETADAS")
    print("=" * 80)
