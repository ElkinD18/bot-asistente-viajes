# Guía de Contribución al Proyecto

## 📋 Información del Proyecto

**Nombre**: Bot Asistente Virtual de Viajes  
**Objetivo**: Procesar solicitudes de viaje en lenguaje natural y convertirlas a JSON con códigos IATA  
**Tipo**: Proyecto académico de minería de datos / NLP  

## 👥 Roles y Responsabilidades

### División de Tareas Sugerida

#### Estudiante 1 ELKIN CHULCA: Procesamiento de Texto
- [ ] Implementar función `extraer_cantidad()`
- [ ] Implementar función `extraer_aerolinea()`
- [ ] Documentar patrones de regex utilizados
- [ ] Crear pruebas unitarias para extracción

#### Estudiante 2 ABDIEL JIMENEZ: NLP y Entidades
- [ ] Implementar función `extraer_fecha()`
- [ ] Implementar función `extraer_ciudades()`
- [ ] Integrar spaCy para NER
- [ ] Documentar diccionarios de meses y aerolíneas

#### Estudiante 3 GADIEL PAHUANQUIZA: Integración API
- [ ] Implementar función `obtener_codigo_iata()`
- [ ] Implementar función `generar_json_final()`
- [ ] Manejo de errores de API
- [ ] Documentar endpoints y respuestas

#### Estudiante 4: Interface y Pruebas
- [ ] Implementar función `asistente()`
- [ ] Crear archivo de pruebas (`test_bot.py`)
- [ ] Crear ejemplos de uso (`ejemplos.py`)
- [ ] Documentación README

## 🔄 Flujo de Trabajo Git

### 1. Clonar el Repositorio

```powershell
git clone https://github.com/USUARIO/bot-asistente-viajes.git
cd bot-asistente-viajes
```

### 2. Crear Rama de Trabajo Personal

```powershell
# Formato: feature/nombre-funcionalidad-iniciales
git checkout -b feature/extraer-cantidad-JS
```

### 3. Realizar Cambios

```powershell
# Hacer modificaciones en el código
# ...

# Ver estado
git status

# Agregar cambios
git add .

# Commit con mensaje descriptivo
git commit -m "Implementar función extraer_cantidad() - Juan Silva"
```

### 4. Sincronizar con Repositorio

```powershell
# Obtener últimos cambios
git pull origin main

# Subir tu rama
git push origin feature/extraer-cantidad-JS
```

### 5. Crear Pull Request (en GitHub)

1. Ve a la página del repositorio en GitHub
2. Verás un botón "Compare & pull request"
3. Añade descripción de tus cambios
4. Asigna reviewers (tus compañeros)
5. Crea el Pull Request

### 6. Revisión de Código

Los compañeros revisan el código y:
- ✅ Aprueban si está correcto
- 💬 Comentan si hay sugerencias
- ❌ Solicitan cambios si hay errores

### 7. Merge a Main

Una vez aprobado, el Pull Request se fusiona a la rama principal.

## 📝 Estándares de Código

### Nomenclatura

```python
# Variables y funciones: snake_case
nombre_ciudad = "Madrid"
def procesar_mensaje(texto):
    pass

# Constantes: MAYUSCULAS
API_KEY = '7e7e62789b'
TIMEOUT = 10

# Clases: PascalCase (si se usan)
class ProcesadorTexto:
    pass
```

### Documentación

```python
def obtener_codigo_iata(ciudad, api_key):
    """
    Obtiene el código IATA de una ciudad usando la API
    
    Args:
        ciudad (str): Nombre de la ciudad
        api_key (str): API key de Air-Port-Codes
    
    Returns:
        str: Código IATA de 3 caracteres o None si no se encuentra
    
    Example:
        >>> obtener_codigo_iata("Madrid", "api_key")
        'MAD'
    """
    pass
```

### Formato de Commits

```
tipo: descripción breve - Autor

Descripción más detallada si es necesaria
```

**Tipos de commits**:
- `feat`: Nueva funcionalidad
- `fix`: Corrección de bug
- `docs`: Documentación
- `test`: Añadir pruebas
- `refactor`: Refactorización de código
- `style`: Cambios de formato

**Ejemplos**:
```
feat: implementar extracción de cantidad - Juan Silva
fix: corregir regex para fechas - María López
docs: añadir ejemplos de uso - Pedro García
test: pruebas para función IATA - Ana Martínez
```

## 🧪 Pruebas

### Ejecutar Pruebas

```powershell
# Ejecutar todas las pruebas
python test_bot.py

# Ejecutar ejemplos
python ejemplos.py
```

### Crear Nuevas Pruebas

```python
def test_nueva_funcionalidad():
    """Descripción de la prueba"""
    # Arrange (preparar)
    mensaje = "Billete de Madrid a París"
    
    # Act (ejecutar)
    resultado = procesar_mensaje(mensaje)
    
    # Assert (verificar)
    assert resultado['origen'] == 'Madrid'
    assert resultado['destino'] == 'París'
    print("✓ Prueba pasada")
```

## 📊 Verificación de Contribuciones

### Ver Commits por Autor

```powershell
# Ver todos los commits de un autor
git log --author="Nombre Apellido"

# Ver estadísticas por autor
git shortlog -sn --all

# Ver líneas añadidas/eliminadas por autor
git log --author="Nombre" --pretty=terse --numstat
```

### Ver Historial Completo

```powershell
# Historial gráfico
git log --all --graph --decorate --oneline

# Detalles de cada commit
git log --pretty=format:"%h - %an, %ar : %s"
```

## 📦 Estructura del Proyecto

```
pro_mineria/
│
├── bot_asistente_viajes.py    # Código principal del bot
├── test_bot.py                # Pruebas del sistema
├── ejemplos.py                # Ejemplos de uso
│
├── corpus-travel.txt          # Datos de entrenamiento (tokenizado)
├── frases-travel.txt          # Frases de ejemplo
│
├── requirements.txt           # Dependencias Python
├── setup.ps1                  # Script de instalación
├── .gitignore                # Archivos a ignorar en Git
│
├── README.md                  # Documentación principal
├── DOCUMENTACION_TECNICA.md   # Documentación técnica
├── GITHUB_SETUP.md           # Guía de configuración Git
└── CONTRIBUCION.md           # Este archivo
```

## 🎯 Checklist de Tareas

### Setup Inicial
- [ ] Clonar repositorio
- [ ] Instalar dependencias (`pip install -r requirements.txt`)
- [ ] Descargar modelo spaCy (`python -m spacy download es_core_news_sm`)
- [ ] Configurar Git con nombre y email
- [ ] Crear rama de trabajo personal

### Desarrollo
- [ ] Implementar función asignada
- [ ] Documentar código con docstrings
- [ ] Añadir comentarios donde sea necesario
- [ ] Probar función individualmente
- [ ] Crear/actualizar pruebas en test_bot.py

### Documentación
- [ ] Actualizar README si es necesario
- [ ] Documentar en DOCUMENTACION_TECNICA.md si aplica
- [ ] Añadir ejemplos en ejemplos.py

### Pre-Commit
- [ ] Ejecutar todas las pruebas
- [ ] Verificar que no hay errores
- [ ] Revisar que el código sigue los estándares
- [ ] Commit con mensaje descriptivo

### Post-Commit
- [ ] Push a rama personal
- [ ] Crear Pull Request
- [ ] Responder a comentarios de revisión
- [ ] Actualizar según feedback

## 🐛 Reporte de Bugs

Si encuentras un bug:

1. **Verificar** que no esté ya reportado en Issues
2. **Crear** un nuevo Issue con:
   - Título descriptivo
   - Pasos para reproducir
   - Comportamiento esperado
   - Comportamiento actual
   - Logs de error (si aplica)

**Template**:
```markdown
**Descripción del Bug**
Breve descripción del problema

**Pasos para Reproducir**
1. Ejecutar '...'
2. Ingresar '...'
3. Ver error

**Comportamiento Esperado**
Qué debería pasar

**Comportamiento Actual**
Qué pasa realmente

**Error/Logs**
```
Mensaje de error
```

**Entorno**
- OS: Windows 10
- Python: 3.9
- Rama: feature/mi-rama
```

## 🤝 Código de Conducta

### Compromisos del Equipo

1. **Comunicación**: Mantener informado al equipo
2. **Respeto**: Valorar el trabajo de todos
3. **Colaboración**: Ayudarse mutuamente
4. **Responsabilidad**: Cumplir con tareas asignadas
5. **Calidad**: Entregar código probado y documentado

### Reuniones Sugeridas

- **Daily Standup** (5 min): ¿Qué hice? ¿Qué haré? ¿Algún bloqueador?
- **Code Review**: Revisar Pull Requests de compañeros
- **Retrospectiva**: Al final del proyecto, ¿qué salió bien/mal?

## 📞 Comunicación

### Canales Recomendados

- **GitHub Issues**: Para bugs y features
- **Pull Request Comments**: Para revisión de código
- **WhatsApp/Discord**: Para comunicación rápida
- **Email**: Para temas formales

### Respuestas Esperadas

- Issues: 24 horas
- Pull Requests: 48 horas
- Mensajes urgentes: 6 horas

## 🎓 Recursos de Aprendizaje

### Git y GitHub
- [Git Basics](https://git-scm.com/book/en/v2/Getting-Started-Git-Basics)
- [GitHub Flow](https://guides.github.com/introduction/flow/)
- [Resolving Merge Conflicts](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts)

### Python y NLP
- [spaCy Documentation](https://spacy.io/usage)
- [Python Regex](https://docs.python.org/3/library/re.html)
- [Requests Library](https://requests.readthedocs.io/)

### APIs
- [Air-Port-Codes API](https://www.air-port-codes.com/api/)
- [REST API Best Practices](https://restfulapi.net/)

## ✅ Entrega Final

### Checklist para Entrega

- [ ] Todas las funcionalidades implementadas
- [ ] Todas las pruebas pasan
- [ ] Código documentado
- [ ] README actualizado
- [ ] Sin código comentado innecesario
- [ ] Sin print() de debug
- [ ] .gitignore configurado
- [ ] Commits bien descritos
- [ ] Pull Requests mergeados a main
- [ ] Link del repositorio compartido

### Información a Entregar

1. **Link del repositorio GitHub**
2. **Commits por estudiante** (screenshot de `git shortlog -sn`)
3. **Documentación README.md**
4. **Video/presentación demostrando el bot** (opcional)

## 📄 Licencia

Este proyecto es para fines educativos. El código puede ser reutilizado con atribución.

---

**¿Preguntas?** Contacta al equipo o crea un Issue en GitHub.
