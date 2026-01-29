# ✅ Checklist de Verificación Pre-Entrega

## 📋 Lista de Verificación Completa

Usa este checklist para asegurar que todo está listo antes de entregar el proyecto.

---

## 1. ✅ Instalación y Configuración

### Dependencias
- [ ] Python 3.7+ instalado
- [ ] `pip install -r requirements.txt` ejecutado sin errores
- [ ] spaCy modelo descargado: `python -m spacy download es_core_news_sm`
- [ ] Todas las librerías importan sin errores

### Verificación
```powershell
# Verificar instalación
python -c "import spacy; import requests; print('✓ Dependencias OK')"
```

---

## 2. ✅ Funcionalidades del Bot

### Función: asistente()
- [ ] Muestra mensaje de bienvenida con nombre de empresa
- [ ] Recibe entrada del usuario
- [ ] Procesa el mensaje correctamente
- [ ] Muestra JSON básico
- [ ] Muestra mensaje de confirmación
- [ ] Muestra JSON final con códigos IATA

### Función: procesar_mensaje()
- [ ] Extrae origen correctamente
- [ ] Extrae destino correctamente
- [ ] Extrae fecha (si existe)
- [ ] Extrae cantidad de billetes
- [ ] Extrae aerolínea (si existe)
- [ ] Retorna diccionario con 5 campos

### Función: obtener_codigo_iata()
- [ ] Se conecta a la API correctamente
- [ ] Usa la API key: 7e7e62789b
- [ ] Retorna código de 3 letras
- [ ] Maneja errores de conexión
- [ ] Maneja ciudades no encontradas

### Función: generar_json_final()
- [ ] Incluye origen y destino
- [ ] Obtiene IATA_from
- [ ] Obtiene IATA_to
- [ ] Convierte fecha a formato dd-mm-yyyy
- [ ] Convierte cantidad a entero (pax)
- [ ] Incluye aerolínea si existe

---

## 3. ✅ Pruebas

### Caso de Prueba Obligatorio
```
Mensaje: "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"
```

**Verificar JSON básico:**
- [ ] origen: "Quito"
- [ ] destino: "Madrid"
- [ ] fecha: "15 de octubre"
- [ ] cantidad: "3"
- [ ] aerolínea: "Iberia"

**Verificar JSON final:**
- [ ] origen: "Quito"
- [ ] destino: "Madrid"
- [ ] IATA_from: "UIO"
- [ ] IATA_to: "MAD"
- [ ] fecha: "15-10-2026" (o año actual)
- [ ] pax: 3 (entero, no string)
- [ ] aerolínea: "Iberia"

### Casos Adicionales
- [ ] Mensaje sin aerolínea funciona
- [ ] Mensaje sin fecha funciona
- [ ] Mensaje sin cantidad usa default 1
- [ ] Números en texto ("tres") se convierten a dígitos

### Ejecutar Pruebas
```powershell
# Prueba completa
python test_bot.py

# Ejemplos
python ejemplos.py
```

---

## 4. ✅ Código

### Calidad del Código
- [ ] Sin errores de sintaxis
- [ ] Sin warnings importantes
- [ ] Código comentado adecuadamente
- [ ] Docstrings en todas las funciones principales
- [ ] Variables con nombres descriptivos
- [ ] Sin código comentado innecesario
- [ ] Sin print() de debug

### Estructura
- [ ] Imports al inicio del archivo
- [ ] Constantes en mayúsculas (API_KEY, MESES, etc.)
- [ ] Funciones bien organizadas
- [ ] Lógica clara y legible

### API Key
- [ ] API key incluida: 7e7e62789b
- [ ] API key funciona correctamente

---

## 5. ✅ Documentación

### README.md
- [ ] Título del proyecto
- [ ] Descripción clara
- [ ] Instrucciones de instalación
- [ ] Ejemplos de uso
- [ ] Estructura del JSON de salida
- [ ] Lista de aerolíneas soportadas
- [ ] Información de la API

### Archivos Adicionales
- [ ] DOCUMENTACION_TECNICA.md existe
- [ ] GITHUB_SETUP.md con instrucciones de Git
- [ ] CONTRIBUCION.md con guía de colaboración
- [ ] RESUMEN_PROYECTO.md con overview completo
- [ ] requirements.txt con dependencias
- [ ] .gitignore configurado

### Comentarios en Código
- [ ] Funciones principales documentadas
- [ ] Docstrings con Args, Returns, Examples
- [ ] Secciones del código separadas con comentarios

---

## 6. ✅ Archivos del Proyecto

### Archivos Obligatorios
- [ ] bot_asistente_viajes.py
- [ ] test_bot.py
- [ ] ejemplos.py
- [ ] requirements.txt
- [ ] README.md

### Archivos Adicionales (Recomendados)
- [ ] setup.ps1 (script de instalación)
- [ ] .gitignore
- [ ] DOCUMENTACION_TECNICA.md
- [ ] GITHUB_SETUP.md
- [ ] CONTRIBUCION.md
- [ ] RESUMEN_PROYECTO.md

### Archivos Originales
- [ ] corpus-travel.txt
- [ ] frases-travel.txt

---

## 7. ✅ Git y GitHub

### Configuración Local
- [ ] Git inicializado: `git init`
- [ ] Git configurado con nombre: `git config user.name`
- [ ] Git configurado con email: `git config user.email`
- [ ] Primer commit realizado

### Repositorio GitHub
- [ ] Repositorio creado en GitHub
- [ ] Nombre descriptivo (ej: bot-asistente-viajes)
- [ ] Descripción agregada
- [ ] Repositorio público o privado según preferencia
- [ ] README.md visible en la página principal

### Commits
- [ ] Commits con mensajes descriptivos
- [ ] Al menos 1 commit por funcionalidad principal
- [ ] Autor identificado en cada commit
- [ ] Historial de commits claro

### Sincronización
- [ ] Repositorio local conectado a GitHub
- [ ] Código subido: `git push origin main`
- [ ] Todos los archivos presentes en GitHub
- [ ] No hay archivos innecesarios subidos

### Verificación
```powershell
# Ver commits locales
git log --oneline

# Ver commits por autor
git shortlog -sn

# Ver estado
git status
```

---

## 8. ✅ Trabajo en Equipo

### Distribución de Trabajo
- [ ] Tareas asignadas a cada miembro
- [ ] Cada miembro ha hecho al menos 1 commit
- [ ] Commits identifican al autor
- [ ] Todos los miembros aparecen en git shortlog

### Colaboración
- [ ] Colaboradores agregados al repositorio (si aplica)
- [ ] Pull requests revisados (si se usaron)
- [ ] Conflictos resueltos (si hubo)

### Documentación de Contribuciones
- [ ] CONTRIBUCION.md lista a los miembros
- [ ] Se pueden verificar aportes individuales
- [ ] Historial de Git refleja el trabajo de cada uno

---

## 9. ✅ Ejecución

### Ejecución Manual
```powershell
# Debe ejecutarse sin errores
python bot_asistente_viajes.py
```

**Verificar:**
- [ ] Muestra mensaje de bienvenida
- [ ] Acepta entrada del usuario
- [ ] Procesa correctamente
- [ ] Muestra JSON básico
- [ ] Muestra mensaje de confirmación
- [ ] Muestra JSON final con IATA
- [ ] No crashea
- [ ] No muestra errores

### Pruebas Automatizadas
```powershell
# Debe pasar todas las pruebas
python test_bot.py
```

**Verificar:**
- [ ] Todas las pruebas pasan
- [ ] Ejemplo obligatorio funciona correctamente
- [ ] No hay errores de API (o maneja bien los errores)

---

## 10. ✅ Entrega

### Información a Entregar
- [ ] Link del repositorio GitHub
- [ ] README con instrucciones claras
- [ ] Código fuente completo
- [ ] Documentación técnica
- [ ] Pruebas funcionales

### Link del Repositorio
```
https://github.com/[USUARIO]/bot-asistente-viajes
```

**Verificar que el link:**
- [ ] Es accesible (público o con permisos)
- [ ] Muestra el README en la página principal
- [ ] Contiene todos los archivos
- [ ] Muestra el historial de commits

### Información Adicional
- [ ] Nombres de todos los miembros del equipo
- [ ] Aportes de cada estudiante documentados
- [ ] Fecha de entrega
- [ ] Cualquier nota especial o aclaración

---

## 11. ✅ Verificación Final

### Última Revisión
- [ ] Ejecutar `python bot_asistente_viajes.py` una vez más
- [ ] Probar con el ejemplo obligatorio
- [ ] Verificar que el JSON final es correcto
- [ ] Revisar que el repositorio GitHub está actualizado
- [ ] Verificar que el README es claro

### Checklist de 5 Minutos
```powershell
# 1. Clonar tu propio repo (en otra carpeta)
git clone https://github.com/[USUARIO]/bot-asistente-viajes.git test-repo
cd test-repo

# 2. Instalar dependencias
pip install -r requirements.txt
python -m spacy download es_core_news_sm

# 3. Ejecutar
python bot_asistente_viajes.py
# Ingresar: "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid"

# 4. Verificar salida
# ¿Muestra JSON básico correcto? ✓
# ¿Muestra JSON final con IATA? ✓
# ¿Funciona sin errores? ✓
```

---

## 12. ✅ Extras (Opcionales pero Recomendados)

### Mejoras
- [ ] Script de instalación automática (setup.ps1)
- [ ] Archivo de ejemplos interactivo
- [ ] Documentación técnica detallada
- [ ] Guía de contribución para equipo
- [ ] Manejo robusto de errores

### Testing
- [ ] Casos de prueba adicionales
- [ ] Pruebas con diferentes formatos de entrada
- [ ] Pruebas de manejo de errores

### Presentación
- [ ] Screenshots del bot funcionando
- [ ] Video demo (opcional)
- [ ] Diagramas de flujo (incluidos en DOCUMENTACION_TECNICA.md)

---

## 📊 Resumen de Verificación

| Categoría | Items | Completados |
|-----------|-------|-------------|
| Instalación | 4 | __ / 4 |
| Funcionalidades | 21 | __ / 21 |
| Pruebas | 12 | __ / 12 |
| Código | 14 | __ / 14 |
| Documentación | 15 | __ / 15 |
| Archivos | 13 | __ / 13 |
| Git/GitHub | 14 | __ / 14 |
| Trabajo en Equipo | 7 | __ / 7 |
| Ejecución | 11 | __ / 11 |
| Entrega | 9 | __ / 9 |
| Verificación Final | 5 | __ / 5 |
| Extras | 7 | __ / 7 |

**Total: __ / 132 items**

---

## 🎯 Criterios de Aprobación Mínimos

### Funcionalidad Básica (Obligatorio)
- ✅ Función asistente() funciona
- ✅ Extrae información a JSON básico
- ✅ Obtiene códigos IATA de API
- ✅ Genera JSON final correcto
- ✅ Caso de prueba obligatorio funciona

### Documentación (Obligatorio)
- ✅ README.md con instrucciones
- ✅ Código comentado
- ✅ requirements.txt

### Git/GitHub (Obligatorio)
- ✅ Repositorio creado
- ✅ Código subido
- ✅ Link compartido
- ✅ Commits por autor visibles

---

## 🚀 ¿Todo Listo?

Si has marcado ✅ en todos los items obligatorios:

1. **Haz el commit final**
   ```powershell
   git add .
   git commit -m "Versión final del proyecto"
   git push origin main
   ```

2. **Copia el link del repositorio**
   ```
   https://github.com/[USUARIO]/bot-asistente-viajes
   ```

3. **Prepara el documento de entrega** con:
   - Link del repositorio
   - Nombres de los estudiantes
   - Breve descripción del proyecto
   - Cualquier nota especial

4. **¡Entregar!** 🎉

---

## 📞 En Caso de Problemas

### Problemas Comunes

**Error: spaCy no encuentra el modelo**
```powershell
python -m spacy download es_core_news_sm
```

**Error: API no responde**
- Verificar conexión a internet
- Verificar API key: 7e7e62789b
- Ver si hay límite de requests alcanzado

**Error: Git no sube archivos**
```powershell
git status  # Ver qué archivos están pendientes
git add .   # Agregar todos
git commit -m "Fix"
git push origin main
```

**Código no funciona al clonar repo**
- Verificar que requirements.txt esté incluido
- Verificar que todos los archivos .py estén subidos
- Ejecutar instalación completa desde cero

---

## ✅ Firma de Verificación

**Verificado por**: _________________

**Fecha**: _________________

**Items completados**: _____ / 132

**Listo para entregar**: [ ] SÍ  [ ] NO

**Notas**:
____________________________________________________________
____________________________________________________________
____________________________________________________________

---

**¡Éxito con la entrega! 🚀🎓**
