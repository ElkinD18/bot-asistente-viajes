# Documentación Técnica del Bot Asistente de Viajes

## Índice
1. [Arquitectura del Sistema](#arquitectura-del-sistema)
2. [Módulos y Funciones](#módulos-y-funciones)
3. [Flujo de Datos](#flujo-de-datos)
4. [Integración con API](#integración-con-api)
5. [Procesamiento de Lenguaje Natural](#procesamiento-de-lenguaje-natural)
6. [Formato de Datos](#formato-de-datos)
7. [Manejo de Errores](#manejo-de-errores)

## Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                     Bot Asistente                           │
│                                                             │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────┐ │
│  │   Usuario    │ ───> │  Procesador  │ ───> │   API    │ │
│  │              │      │     NLP      │      │   IATA   │ │
│  └──────────────┘      └──────────────┘      └──────────┘ │
│         │                     │                     │      │
│         │                     ▼                     │      │
│         │              ┌──────────────┐             │      │
│         │              │   JSON Base  │             │      │
│         │              └──────────────┘             │      │
│         │                     │                     │      │
│         │                     ▼                     │      │
│         │              ┌──────────────┐ <───────────┘      │
│         │              │  JSON Final  │                    │
│         │              └──────────────┘                    │
│         │                     │                            │
│         └─────────────────────┘                            │
└─────────────────────────────────────────────────────────────┘
```

## Módulos y Funciones

### 1. Módulo de Entrada: `asistente()`

**Propósito**: Punto de entrada principal del bot.

**Flujo**:
1. Muestra mensaje de bienvenida
2. Recibe entrada del usuario
3. Procesa el mensaje
4. Muestra resultados en formato JSON
5. Genera mensaje de confirmación

**Código**:
```python
def asistente():
    nombre_empresa = "TravelBot Pro"
    print(f"\nHola, bienvenido a {nombre_empresa}. ¿Cómo te puedo ayudar?\n")
    mensaje_usuario = input("Usuario: ")
    # ... procesamiento ...
```

### 2. Módulo de Procesamiento: `procesar_mensaje(mensaje)`

**Propósito**: Extrae información estructurada del texto del usuario.

**Entrada**: 
```python
mensaje = "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"
```

**Salida**:
```json
{
  "origen": "Quito",
  "destino": "Madrid",
  "fecha": "15 de octubre",
  "cantidad": "3",
  "aerolínea": "Iberia"
}
```

**Componentes**:
- `extraer_cantidad()`: Detecta número de billetes
- `extraer_aerolinea()`: Identifica la aerolínea
- `extraer_fecha()`: Extrae día y mes
- `extraer_ciudades()`: Identifica origen y destino

### 3. Módulo de API: `obtener_codigo_iata(ciudad, api_key)`

**Propósito**: Convierte nombres de ciudades a códigos IATA.

**API Utilizada**: Air-Port-Codes API
- **Endpoint**: `https://www.air-port-codes.com/api/v1/autocomplete`
- **Método**: GET
- **Autenticación**: API Key en parámetros

**Ejemplo de Request**:
```http
GET https://www.air-port-codes.com/api/v1/autocomplete?term=Madrid&key=7e7e62789b
```

**Ejemplo de Response**:
```json
{
  "airports": [
    {
      "iata": "MAD",
      "name": "Adolfo Suárez Madrid-Barajas Airport",
      "city": "Madrid",
      "country": "Spain"
    }
  ]
}
```

**Manejo de Errores**:
- Timeout: 10 segundos
- Códigos HTTP: 200 = éxito, otros = error
- Retorna `None` si no encuentra el código

### 4. Módulo de Transformación: `generar_json_final(info_basica, api_key)`

**Propósito**: Combina información básica con códigos IATA.

**Transformaciones**:
1. Obtiene códigos IATA para origen y destino
2. Convierte fecha a formato dd-mm-yyyy
3. Convierte cantidad a entero (pax)
4. Mantiene nombres de ciudades y aerolínea

**Antes**:
```json
{
  "origen": "Quito",
  "destino": "Madrid",
  "fecha": "15 de octubre",
  "cantidad": "3",
  "aerolínea": "Iberia"
}
```

**Después**:
```json
{
  "origen": "Quito",
  "destino": "Madrid",
  "IATA_from": "UIO",
  "IATA_to": "MAD",
  "fecha": "15-10-2026",
  "pax": 3,
  "aerolínea": "Iberia"
}
```

## Flujo de Datos

### Diagrama de Secuencia

```
Usuario          Bot             NLP            API           JSON
  │              │               │              │              │
  │─────msg─────>│               │              │              │
  │              │──extract────>│              │              │
  │              │<───info──────┤              │              │
  │              │                              │              │
  │              │──request ciudad─────────────>│              │
  │              │<────IATA code────────────────┤              │
  │              │                              │              │
  │              │──────────────────────────────┼─────build───>│
  │              │<─────────────────────────────┼───final──────┤
  │<───result───┤                              │              │
```

## Procesamiento de Lenguaje Natural

### Técnicas Utilizadas

#### 1. **Expresiones Regulares (Regex)**
- Extracción de fechas: `r'(\d+)\s+de\s+(\w+)'`
- Extracción de ciudades: `r'de\s+([A-Z][a-z]+)\s+a\s+([A-Z][a-z]+)'`
- Extracción de cantidades: `r'(\d+)\s+billete'`

#### 2. **spaCy NER (Named Entity Recognition)**
- Identifica entidades de tipo `LOC` (localización)
- Identifica entidades de tipo `GPE` (entidad geopolítica)
- Fallback a regex si NER no encuentra resultados

#### 3. **Diccionarios y Listas**
```python
MESES = {
    'enero': '01', 'febrero': '02', 'marzo': '03',
    # ...
}

AEROLINEAS = [
    'Iberia', 'Lufthansa', 'AirEuropa',
    # ...
]
```

### Ejemplo de Análisis

**Input**: "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"

**Paso 1 - Tokenización**:
```
['Comprar', 'tres', 'billetes', 'para', 'el', '15', 'de', 'octubre', 
 'con', 'Iberia', 'de', 'Quito', 'a', 'Madrid']
```

**Paso 2 - Extracción de Entidades**:
- Cantidad: "tres" → 3
- Fecha: "15 de octubre" → "15 de octubre"
- Aerolínea: "Iberia" → "Iberia"
- Ciudades: "Quito", "Madrid"

**Paso 3 - Clasificación**:
- "Quito" (antes de "a") → origen
- "Madrid" (después de "a") → destino

## Formato de Datos

### JSON Básico (Nivel 1)

```json
{
  "origen": "string - Nombre de ciudad origen",
  "destino": "string - Nombre de ciudad destino",
  "fecha": "string - Formato: 'dd de mes'",
  "cantidad": "string - Número de billetes",
  "aerolínea": "string | null - Nombre de aerolínea"
}
```

### JSON Final (Nivel 2)

```json
{
  "origen": "string - Nombre de ciudad origen",
  "destino": "string - Nombre de ciudad destino",
  "IATA_from": "string - 3 caracteres - Código aeropuerto origen",
  "IATA_to": "string - 3 caracteres - Código aeropuerto destino",
  "fecha": "string - Formato: dd-mm-yyyy",
  "pax": "integer - Número de pasajeros",
  "aerolínea": "string | null - Nombre de aerolínea (opcional)"
}
```

### Validación de Campos

| Campo | Tipo | Validación | Ejemplo |
|-------|------|------------|---------|
| origen | String | Capitalizado, sin números | "Madrid" |
| destino | String | Capitalizado, sin números | "París" |
| IATA_from | String | Exactamente 3 letras mayúsculas | "MAD" |
| IATA_to | String | Exactamente 3 letras mayúsculas | "CDG" |
| fecha | String | Formato dd-mm-yyyy | "15-10-2026" |
| pax | Integer | Número positivo >= 1 | 3 |
| aerolínea | String | Nombre completo | "Iberia" |

## Manejo de Errores

### Errores de API

```python
try:
    response = requests.get(url, params=params, timeout=10)
    if response.status_code == 200:
        # Procesar respuesta
    else:
        print(f"Error en API: {response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"Error de conexión: {e}")
    return None
```

### Errores de Procesamiento

| Situación | Manejo | Resultado |
|-----------|--------|-----------|
| Ciudad no encontrada | Retorna `None` en IATA | Campo omitido en JSON |
| Fecha no detectada | `None` | Campo omitido en JSON |
| Sin cantidad especificada | Default: "1" | pax = 1 |
| Sin aerolínea | `None` | Campo puede estar ausente |
| spaCy no disponible | Fallback a regex | Funcionalidad reducida |

### Valores por Defecto

```python
resultado = {
    'origen': None,
    'destino': None,
    'fecha': None,
    'cantidad': '1',  # Default
    'aerolínea': None
}
```

## Casos de Prueba

### Caso 1: Solicitud Completa
**Input**: "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"

**Output Esperado**:
```json
{
  "origen": "Quito",
  "destino": "Madrid",
  "IATA_from": "UIO",
  "IATA_to": "MAD",
  "fecha": "15-10-2026",
  "pax": 3,
  "aerolínea": "Iberia"
}
```

### Caso 2: Sin Aerolínea
**Input**: "Dos billetes de Barcelona a Roma el 5 de mayo"

**Output Esperado**:
```json
{
  "origen": "Barcelona",
  "destino": "Roma",
  "IATA_from": "BCN",
  "IATA_to": "FCO",
  "fecha": "05-05-2026",
  "pax": 2
}
```

### Caso 3: Sin Fecha
**Input**: "Billete de Madrid a París con Air France"

**Output Esperado**:
```json
{
  "origen": "Madrid",
  "destino": "París",
  "IATA_from": "MAD",
  "IATA_to": "CDG",
  "pax": 1,
  "aerolínea": "Air France"
}
```

## Optimizaciones Futuras

1. **Caché de códigos IATA**: Almacenar códigos obtenidos para evitar llamadas repetidas
2. **Detección de errores gramaticales**: Corrección automática de typos
3. **Soporte multiidioma**: Procesamiento en inglés, francés, etc.
4. **Fechas relativas**: "mañana", "próximo lunes", etc.
5. **Preferencias de vuelo**: "directo", "escala", "económico", etc.
6. **Base de datos de aeropuertos**: Caché local de códigos IATA

## Dependencias del Sistema

```
Python >= 3.7
├── spacy >= 3.0.0
│   └── es_core_news_sm (modelo)
└── requests >= 2.25.0
```

## Configuración

```python
# API Key
API_KEY = '7e7e62789b'

# Timeout de API
TIMEOUT = 10  # segundos

# URL de API
API_URL = "https://www.air-port-codes.com/api/v1/autocomplete"
```

## Seguridad

⚠️ **Nota de Seguridad**: La API key está hardcodeada en el código para este proyecto educativo. En un entorno de producción:

1. Usar variables de entorno
2. Almacenar en archivo `.env` (excluido de Git)
3. Usar servicios de gestión de secretos
4. Rotar keys periódicamente

**Ejemplo con variables de entorno**:
```python
import os
API_KEY = os.getenv('AIRPORT_API_KEY', 'default_key')
```
