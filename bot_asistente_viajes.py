"""
Bot Asistente Virtual de Viajes
Procesa solicitudes de billetes de avión y obtiene códigos IATA de aeropuertos
"""

import re
import json
import requests
from datetime import datetime
import spacy

# Cargar modelo de spaCy para español
try:
    nlp = spacy.load('es_core_news_sm')
except:
    print("Por favor instala el modelo: python -m spacy download es_core_news_sm")
    nlp = None

# API Key para Air-Port-Codes
API_KEY = '7e7e62789b'

# Diccionario de aerolíneas
AEROLINEAS = [
    'Iberia', 'Lufthansa', 'AirEuropa', 'Air Europa', 'Ryanair', 
    'Vueling', 'Air France', 'KLM', 'British Airways', 'Emirates',
    'Qatar Airways', 'American Airlines', 'Delta', 'United'
]

# Diccionario de meses
MESES = {
    'enero': '01', 'febrero': '02', 'marzo': '03', 'abril': '04',
    'mayo': '05', 'junio': '06', 'julio': '07', 'agosto': '08',
    'septiembre': '09', 'octubre': '10', 'noviembre': '11', 'diciembre': '12'
}


def extraer_cantidad(texto):
    """Extrae la cantidad de billetes del texto"""
    # Buscar números escritos en palabras
    numeros_texto = {
        'un': 1, 'uno': 1, 'una': 1, 'dos': 2, 'tres': 3, 'cuatro': 4,
        'cinco': 5, 'seis': 6, 'siete': 7, 'ocho': 8, 'nueve': 9, 'diez': 10
    }
    
    # Buscar números directamente
    match = re.search(r'(\d+)\s+billete', texto.lower())
    if match:
        return match.group(1)
    
    # Buscar números escritos en palabras
    for palabra, numero in numeros_texto.items():
        if re.search(rf'\b{palabra}\s+billete', texto.lower()):
            return str(numero)
    
    # Por defecto, 1 billete
    return '1'


def extraer_aerolinea(texto):
    """Extrae el nombre de la aerolínea del texto"""
    texto_lower = texto.lower()
    for aerolinea in AEROLINEAS:
        if aerolinea.lower() in texto_lower:
            return aerolinea
    return None


def extraer_fecha(texto):
    """Extrae la fecha del texto en formato dd de mes"""
    # Buscar patrón: número + de + mes
    patron = r'(\d+)\s+de\s+(\w+)'
    match = re.search(patron, texto.lower())
    
    if match:
        dia = match.group(1)
        mes = match.group(2).lower()
        return f"{dia} de {mes}"
    
    # Buscar solo el mes
    for mes in MESES.keys():
        if mes in texto.lower():
            return f"1 de {mes}"
    
    return None


def extraer_ciudades(texto):
    """Extrae origen y destino usando spaCy"""
    if nlp is None:
        return extraer_ciudades_regex(texto)
    
    doc = nlp(texto)
    ciudades = []
    
    # Buscar entidades de tipo LOC (localización) o GPE (entidad geopolítica)
    for ent in doc.ents:
        if ent.label_ in ['LOC', 'GPE']:
            ciudades.append(ent.text)
    
    # Si no encuentra con NER, usar regex
    if len(ciudades) < 2:
        return extraer_ciudades_regex(texto)
    
    return ciudades[0], ciudades[1]


def extraer_ciudades_regex(texto):
    """Extrae origen y destino usando patrones de texto"""
    # Patrones comunes: "de X a Y", "X a Y"
    patron1 = r'de\s+([A-Z][a-záéíóúñ]+)\s+a\s+([A-Z][a-záéíóúñ]+)'
    patron2 = r'([A-Z][a-záéíóúñ]+)\s+a\s+([A-Z][a-záéíóúñ]+)'
    
    match = re.search(patron1, texto)
    if match:
        return match.group(1), match.group(2)
    
    match = re.search(patron2, texto)
    if match:
        return match.group(1), match.group(2)
    
    return None, None


def procesar_mensaje(mensaje):
    """
    Procesa el mensaje del usuario y extrae la información relevante
    
    Args:
        mensaje (str): Mensaje del usuario
    
    Returns:
        dict: Diccionario con la información extraída
    """
    resultado = {
        'origen': None,
        'destino': None,
        'fecha': None,
        'cantidad': None,
        'aerolínea': None
    }
    
    # Extraer cantidad
    resultado['cantidad'] = extraer_cantidad(mensaje)
    
    # Extraer aerolínea
    resultado['aerolínea'] = extraer_aerolinea(mensaje)
    
    # Extraer fecha
    resultado['fecha'] = extraer_fecha(mensaje)
    
    # Extraer ciudades
    origen, destino = extraer_ciudades(mensaje)
    resultado['origen'] = origen
    resultado['destino'] = destino
    
    return resultado


def obtener_codigo_iata(ciudad, api_key):
    """
    Obtiene el código IATA de una ciudad usando la API de Air-Port-Codes
    
    Args:
        ciudad (str): Nombre de la ciudad
        api_key (str): API key de Air-Port-Codes
    
    Returns:
        str: Código IATA de 3 caracteres o None si no se encuentra
    """
    # API endpoint
    url = "https://www.air-port-codes.com/api/v1/autocomplete"
    
    # Parámetros de la solicitud
    params = {
        'term': ciudad,
        'key': api_key
    }
    
    headers = {
        'Accept': 'application/json'
    }
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            # Obtener el primer resultado si existe
            if 'airports' in data and len(data['airports']) > 0:
                return data['airports'][0]['iata']
            elif isinstance(data, list) and len(data) > 0:
                # Algunos formatos de respuesta pueden variar
                if 'iata' in data[0]:
                    return data[0]['iata']
        else:
            print(f"Error en API: {response.status_code} - {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")
    
    return None


def convertir_fecha_formato(fecha_texto):
    """
    Convierte fecha de formato 'dd de mes' a 'dd-mm-yyyy'
    
    Args:
        fecha_texto (str): Fecha en formato 'dd de mes'
    
    Returns:
        str: Fecha en formato dd-mm-yyyy
    """
    if not fecha_texto:
        return None
    
    # Extraer día y mes
    match = re.search(r'(\d+)\s+de\s+(\w+)', fecha_texto.lower())
    if match:
        dia = match.group(1).zfill(2)  # Agregar 0 si es necesario
        mes_nombre = match.group(2).lower()
        
        if mes_nombre in MESES:
            mes = MESES[mes_nombre]
            año = datetime.now().year  # Usar año actual
            
            return f"{dia}-{mes}-{año}"
    
    return None


def generar_json_final(info_basica, api_key):
    """
    Genera el JSON final con códigos IATA
    
    Args:
        info_basica (dict): Información básica extraída del mensaje
        api_key (str): API key de Air-Port-Codes
    
    Returns:
        dict: JSON final con códigos IATA
    """
    json_final = {}
    
    # Agregar origen y destino con nombres
    if info_basica['origen']:
        json_final['origen'] = info_basica['origen']
    
    if info_basica['destino']:
        json_final['destino'] = info_basica['destino']
    
    # Obtener códigos IATA
    if info_basica['origen']:
        iata_from = obtener_codigo_iata(info_basica['origen'], api_key)
        if iata_from:
            json_final['IATA_from'] = iata_from
    
    if info_basica['destino']:
        iata_to = obtener_codigo_iata(info_basica['destino'], api_key)
        if iata_to:
            json_final['IATA_to'] = iata_to
    
    # Convertir y agregar fecha
    if info_basica['fecha']:
        fecha_formateada = convertir_fecha_formato(info_basica['fecha'])
        if fecha_formateada:
            json_final['fecha'] = fecha_formateada
    
    # Agregar número de pasajeros (Pax)
    if info_basica['cantidad']:
        json_final['pax'] = int(info_basica['cantidad'])
    
    # Agregar aerolínea si existe
    if info_basica['aerolínea']:
        json_final['aerolínea'] = info_basica['aerolínea']
    
    return json_final


def asistente():
    """
    Función principal del asistente virtual
    Interactúa con el usuario y procesa su solicitud
    """
    # Mensaje de bienvenida
    nombre_empresa = "TravelBot Pro"
    print(f"\nHola, bienvenido a {nombre_empresa}. ¿Cómo te puedo ayudar?\n")
    
    # Obtener entrada del usuario
    mensaje_usuario = input("Usuario: ")
    
    # Procesar el mensaje
    print(f"\nProcesando tu solicitud...\n")
    
    # Extraer información básica
    info_basica = procesar_mensaje(mensaje_usuario)
    
    # Mostrar información extraída (JSON básico)
    print("=" * 60)
    print("INFORMACIÓN EXTRAÍDA:")
    print("=" * 60)
    print(json.dumps(info_basica, indent=2, ensure_ascii=False))
    print()
    
    # Generar mensaje de confirmación
    if info_basica['destino'] and info_basica['origen']:
        fecha_str = info_basica['fecha'] if info_basica['fecha'] else "la fecha indicada"
        aerolinea_str = f"con {info_basica['aerolínea']}" if info_basica['aerolínea'] else ""
        
        print(f"Perfecto, comienzo la búsqueda de tu viaje a {info_basica['destino']} "
              f"desde {info_basica['origen']} para el {fecha_str} {aerolinea_str}.")
        print()
        
        # Generar JSON final con códigos IATA
        print("=" * 60)
        print("OBTENIENDO CÓDIGOS IATA...")
        print("=" * 60)
        
        json_final = generar_json_final(info_basica, API_KEY)
        
        print("\nJSON FINAL CON CÓDIGOS IATA:")
        print("=" * 60)
        print(json.dumps(json_final, indent=2, ensure_ascii=False))
        print("=" * 60)
    else:
        print("Lo siento, no pude entender completamente tu solicitud.")
        print("Por favor, asegúrate de incluir origen y destino.")


def procesar_mensaje_directo(mensaje):
    """
    Función auxiliar para procesar un mensaje directamente sin interacción
    Útil para pruebas
    
    Args:
        mensaje (str): Mensaje a procesar
    
    Returns:
        tuple: (info_basica, json_final)
    """
    info_basica = procesar_mensaje(mensaje)
    json_final = generar_json_final(info_basica, API_KEY)
    
    return info_basica, json_final


# Ejemplo de uso
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("BOT ASISTENTE VIRTUAL DE VIAJES")
    print("=" * 60)
    
    # Opción 1: Ejecutar asistente interactivo
    asistente()
    
    # Opción 2: Ejemplo de procesamiento directo
    print("\n\n" + "=" * 60)
    print("EJEMPLO DE PROCESAMIENTO DIRECTO:")
    print("=" * 60)
    
    mensaje_ejemplo = "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"
    print(f"\nMensaje: {mensaje_ejemplo}\n")
    
    info, json_final = procesar_mensaje_directo(mensaje_ejemplo)
    
    print("Información básica extraída:")
    print(json.dumps(info, indent=2, ensure_ascii=False))
    print("\nJSON final con códigos IATA:")
    print(json.dumps(json_final, indent=2, ensure_ascii=False))
