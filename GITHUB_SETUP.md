# Guía para Subir el Proyecto a GitHub

## Paso 1: Inicializar el repositorio Git

Abre PowerShell en la carpeta del proyecto y ejecuta:

```powershell
cd "C:\Users\cuent\OneDrive\Escritorio\pro_mineria"
git init
```

## Paso 2: Configurar Git (si es primera vez)

```powershell
git config --global user.name "Tu Nombre"
git config --global user.email "tu.email@ejemplo.com"
```

## Paso 3: Agregar archivos al repositorio

```powershell
git add .
git commit -m "Commit inicial: Bot Asistente de Viajes con API IATA"
```

## Paso 4: Crear repositorio en GitHub

1. Ve a https://github.com
2. Inicia sesión en tu cuenta
3. Haz clic en el botón "+" en la esquina superior derecha
4. Selecciona "New repository"
5. Nombre sugerido: `bot-asistente-viajes`
6. Descripción: "Bot asistente virtual para búsqueda de vuelos con códigos IATA"
7. Selecciona "Public" o "Private" según tu preferencia
8. **NO** marques "Initialize this repository with a README"
9. Haz clic en "Create repository"

## Paso 5: Conectar repositorio local con GitHub

GitHub te mostrará comandos similares a estos (reemplaza `USUARIO` con tu nombre de usuario):

```powershell
git remote add origin https://github.com/USUARIO/bot-asistente-viajes.git
git branch -M main
git push -u origin main
```

## Paso 6: Verificar que se subió correctamente

Ve a la URL de tu repositorio en GitHub y verifica que todos los archivos estén presentes:

- bot_asistente_viajes.py
- test_bot.py
- requirements.txt
- README.md
- setup.ps1
- .gitignore
- corpus-travel.txt
- frases-travel.txt

## Paso 7: Añadir colaboradores (si es un trabajo en equipo)

1. En tu repositorio de GitHub, ve a "Settings"
2. En el menú lateral, selecciona "Collaborators"
3. Haz clic en "Add people"
4. Busca a tus compañeros por nombre de usuario o email
5. Envía la invitación

## Verificar aportes de cada estudiante

Para verificar las contribuciones de cada miembro del equipo:

### Ver historial de commits:
```powershell
git log --all --oneline --graph --decorate
```

### Ver commits por autor:
```powershell
git log --author="Nombre del Autor"
```

### Ver estadísticas de contribuciones:
```powershell
git shortlog -sn
```

### En GitHub:
1. Ve a la pestaña "Insights"
2. Selecciona "Contributors"
3. Verás gráficos de las contribuciones de cada colaborador

## Comandos útiles para trabajo en equipo

### Antes de empezar a trabajar (obtener últimos cambios):
```powershell
git pull origin main
```

### Después de hacer cambios:
```powershell
git add .
git commit -m "Descripción clara de los cambios"
git push origin main
```

### Ver estado actual:
```powershell
git status
```

### Ver diferencias:
```powershell
git diff
```

## Estructura de commits recomendada

Cada estudiante debe hacer commits con mensajes descriptivos:

```powershell
git commit -m "Implementar función de extracción de ciudades - [Nombre]"
git commit -m "Agregar integración con API IATA - [Nombre]"
git commit -m "Crear función de procesamiento de fechas - [Nombre]"
git commit -m "Añadir pruebas unitarias - [Nombre]"
```

## Enlace del Repositorio

Una vez creado el repositorio, el enlace será:
```
https://github.com/TU_USUARIO/bot-asistente-viajes
```

Comparte este enlace con tu profesor/instructor.

## Buenas Prácticas

1. **Commits frecuentes**: Haz commits pequeños y frecuentes
2. **Mensajes claros**: Describe qué cambios hiciste y por qué
3. **Pull antes de Push**: Siempre haz `git pull` antes de `git push` para evitar conflictos
4. **Ramas para features**: Considera usar ramas para nuevas funcionalidades:
   ```powershell
   git checkout -b feature/nueva-funcionalidad
   git checkout main
   git merge feature/nueva-funcionalidad
   ```

## Solución de Problemas Comunes

### Error: "Updates were rejected"
```powershell
git pull origin main --rebase
git push origin main
```

### Ver archivos que se van a subir:
```powershell
git status
```

### Deshacer último commit (sin perder cambios):
```powershell
git reset --soft HEAD~1
```

### Ignorar cambios en un archivo:
```powershell
git restore nombre-archivo.py
```
