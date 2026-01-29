# Bot Asistente Virtual de Viajes

Este proyecto implementa un bot asistente virtual que procesa solicitudes de viajes y obtiene información de vuelos, incluyendo códigos IATA de aeropuertos.

## Características

1. **Asistente Virtual Interactivo**: Saluda al usuario y procesa sus solicitudes de viaje
2. **Extracción de Información**: Extrae automáticamente:
   - Origen y destino
   - Fecha de viaje
   - Cantidad de billetes
   - Aerolínea preferida
3. **Códigos IATA**: Obtiene códigos IATA de aeropuertos usando la API de Air-Port-Codes
4. **Formato JSON**: Genera JSON estructurado con toda la información

## Instalación

### Opción 1: Instalación Automática con Entorno Virtual (Recomendado)

```powershell
.\setup.ps1
```

Este script automáticamente:
- Verifica Python
- Crea un entorno virtual (venv)
- Instala todas las dependencias
- Descarga el modelo de spaCy

### Opción 2: Instalación Manual

#### 1. Crear y activar entorno virtual

```powershell
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
.\venv\Scripts\Activate.ps1
```

#### 2. Instalar dependencias

```powershell
pip install -r requirements.txt
```

#### 3. Descargar modelo de spaCy para español

```powershell
python -m spacy download es_core_news_sm
```

### Activar el Entorno Virtual (después de la instalación)

Cada vez que abras una nueva terminal, activa el entorno virtual:

```powershell
# Opción 1: Script de activación
.\activar.ps1

# Opción 2: Manual
.\venv\Scripts\Activate.ps1
```

## Uso

### Modo Interactivo

```powershell
python bot_asistente_viajes.py
```

El bot te saludará y te pedirá tu solicitud. Ejemplos de mensajes:

- "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"
- "Quiero 2 billetes de Madrid a Frankfurt en Septiembre"
- "Necesito comprar un billete a Madrid el 5 de Agosto"
- "Billete barato AirEuropa de Madrid a Sevilla"

### Uso Programático

```python
from bot_asistente_viajes import procesar_mensaje_directo

mensaje = "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"
info_basica, json_final = procesar_mensaje_directo(mensaje)

print(info_basica)
# {'origen': 'Quito', 'destino': 'Madrid', 'fecha': '15 de octubre', 
#  'cantidad': '3', 'aerolínea': 'Iberia'}

print(json_final)
# {'origen': 'Madrid', 'destino': 'Frankfurt', 'IATA_from': 'MAD', 
#  'IATA_to': 'FRA', 'fecha': '15-08-2026', 'pax': 3, 'aerolínea': 'Iberia'}
```

## Estructura del JSON de Salida

### JSON Básico (Información Extraída)
```json
{
  "origen": "Quito",
  "destino": "Madrid",
  "fecha": "15 de octubre",
  "cantidad": "3",
  "aerolínea": "Iberia"
}
```

### JSON Final (Con Códigos IATA)
```json
{
  "origen": "Madrid",
  "destino": "Frankfurt",
  "IATA_from": "MAD",
  "IATA_to": "FRA",
  "fecha": "15-08-2026",
  "pax": 3,
  "aerolínea": "Iberia"
}
```

## API Utilizada

- **Air-Port-Codes API**: Para obtener códigos IATA de aeropuertos
- **API Key**: 7e7e62789b (incluida en el código)

## Funciones Principales

### `asistente()`
Función principal que ejecuta el asistente interactivo.

### `procesar_mensaje(mensaje)`
Extrae información básica del mensaje del usuario.

**Parámetros:**
- `mensaje` (str): Mensaje del usuario

**Retorna:**
- dict: Diccionario con origen, destino, fecha, cantidad y aerolínea

### `obtener_codigo_iata(ciudad, api_key)`
Obtiene el código IATA de una ciudad usando la API.

**Parámetros:**
- `ciudad` (str): Nombre de la ciudad
- `api_key` (str): API key de Air-Port-Codes

**Retorna:**
- str: Código IATA de 3 caracteres

### `generar_json_final(info_basica, api_key)`
Genera el JSON final con códigos IATA y formato de fecha correcto.

**Parámetros:**
- `info_basica` (dict): Información básica extraída
- `api_key` (str): API key de Air-Port-Codes

**Retorna:**
- dict: JSON final con códigos IATA

### `procesar_mensaje_directo(mensaje)`
Procesa un mensaje directamente sin interacción del usuario.

**Parámetros:**
- `mensaje` (str): Mensaje a procesar

**Retorna:**
- tuple: (info_basica, json_final)

## Ejemplo Completo

```python
# Ejecutar el asistente
from bot_asistente_viajes import asistente

asistente()
```

**Salida esperada:**
```
Hola, bienvenido a TravelBot Pro. ¿Cómo te puedo ayudar?

Usuario: Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid

Procesando tu solicitud...

============================================================
INFORMACIÓN EXTRAÍDA:
============================================================
{
  "origen": "Quito",
  "destino": "Madrid",
  "fecha": "15 de octubre",
  "cantidad": "3",
  "aerolínea": "Iberia"
}

Perfecto, comienzo la búsqueda de tu viaje a Madrid desde Quito para el 15 de octubre con Iberia.

============================================================
OBTENIENDO CÓDIGOS IATA...
============================================================

JSON FINAL CON CÓDIGOS IATA:
============================================================
{
  "origen": "Quito",
  "destino": "Madrid",
  "IATA_from": "UIO",
  "IATA_to": "MAD",
  "fecha": "15-10-2026",
  "pax": 3,
  "aerolínea": "Iberia"
}
============================================================
```

## Aerolíneas Soportadas

- Iberia
- Lufthansa
- AirEuropa / Air Europa
- Ryanair
- Vueling
- Air France
- KLM
- British Airways
- Emirates
- Qatar Airways
- American Airlines
- Delta
- United

## Notas

- El bot utiliza expresiones regulares y procesamiento de lenguaje natural (spaCy) para extraer información
- Si spaCy no está disponible, el bot usa solo expresiones regulares
- La fecha se formatea automáticamente a dd-mm-yyyy
- La cantidad por defecto es 1 billete si no se especifica
- Los códigos IATA se obtienen en tiempo real de la API

## Contribuciones

Para verificar los aportes de cada estudiante, revisar el historial de commits en el repositorio Git.

## Licencia

Este proyecto es para fines educativos.
