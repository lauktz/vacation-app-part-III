# 🍎 Guía de Instalación para Mac

## ✅ Requisitos Previos - Solo necesitas Docker!

**NO necesitas instalar MySQL ni Python ni Node.js** - Docker se encarga de todo.

---

## 📥 Paso 1: Instalar Docker Desktop

### Opción A: Descarga Directa (Recomendado)

1. **Ve a la página de Docker:**
   - Abre tu navegador: https://www.docker.com/products/docker-desktop/

2. **Descarga Docker Desktop para Mac:**
   - Click en "Download for Mac"
   - Elige según tu chip:
     - **Mac con Apple Silicon (M1/M2/M3)**: Descarga "Apple Chip"
     - **Mac con Intel**: Descarga "Intel Chip"
   
   > Para saber qué chip tienes: Click en  (manzana) → "About This Mac" → Ve "Chip" o "Processor"

3. **Instala Docker Desktop:**
   ```bash
   # Abre el archivo .dmg descargado
   # Arrastra Docker.app a la carpeta Applications
   # Abre Docker desde Applications
   ```

4. **Acepta los permisos:**
   - Docker pedirá permisos de administrador
   - Ingresa tu contraseña de Mac

5. **Verifica que Docker esté corriendo:**
   - Deberías ver el ícono de Docker (una ballena) en la barra superior
   - El ícono debe estar "quieto" (no animado)

### Opción B: Con Homebrew

Si tienes Homebrew instalado:

```bash
brew install --cask docker
```

Luego abre Docker Desktop desde Applications.

---

## ✅ Paso 2: Verificar Docker en Terminal

Abre Terminal (⌘ + Espacio, escribe "Terminal"):

```bash
# Verificar versión de Docker
docker --version
# Debería mostrar: Docker version 24.x.x o similar

# Verificar Docker Compose
docker-compose --version
# Debería mostrar: Docker Compose version v2.x.x o similar

# Test rápido
docker run hello-world
# Debería descargar y ejecutar un contenedor de prueba
```

Si todo funciona, ¡estás listo! 🎉

---

## 🚀 Paso 3: Iniciar el Proyecto

### 3.1. Navega al directorio del proyecto

```bash
# En Terminal
cd "/Users/laurakatz/Library/Mobile Documents/com~apple~CloudDocs/Documents/John bryce learning/project-III"
```

### 3.2. Verifica que tienes los archivos necesarios

```bash
# Debe mostrar docker-compose.yml
ls -la docker-compose.yml

# Debe mostrar las carpetas
ls -d vacation-app-part-I-main react-app
```

### 3.3. Inicia todos los servicios

```bash
# Construir e iniciar todos los contenedores
docker-compose up -d

# Esto hará:
# 1. Descargar MySQL image (primera vez, ~500MB)
# 2. Construir Flask backend image
# 3. Construir React frontend image  
# 4. Crear la red y volúmenes
# 5. Iniciar los 3 contenedores
```

**Nota**: La primera vez tomará 5-10 minutos porque debe descargar imágenes y construir.

### 3.4. Monitorear el inicio

```bash
# Ver logs de todos los servicios
docker-compose logs -f

# O ver logs de un servicio específico:
docker-compose logs -f mysql
docker-compose logs -f flask_backend
docker-compose logs -f react_frontend
```

**Espera a ver este mensaje de MySQL:**
```
[Server] /usr/sbin/mysqld: ready for connections
```

Presiona `Ctrl+C` para salir de los logs.

---

## 🌐 Paso 4: Acceder a la Aplicación

Una vez que todos los servicios estén corriendo:

### Frontend (React)
- **URL**: http://localhost
- Abre en tu navegador Chrome/Safari/Firefox

### Backend API (Flask)
- **URL**: http://localhost:5003
- Test: http://localhost:5003/ (deberías ver `{"status": "ok", ...}`)

### MySQL Database
- **Host**: localhost
- **Port**: 3306
- **User**: vacations_user
- **Password**: vacations_pass
- **Database**: vacations_db

---

## 📊 Paso 5: Verificar que Todo Funciona

### Verificar contenedores corriendo:

```bash
docker-compose ps
```

Deberías ver 3 servicios:
```
NAME                  STATUS          PORTS
vacations_mysql       Up             0.0.0.0:3306->3306/tcp
vacations_flask       Up             0.0.0.0:5003->5003/tcp
vacations_react       Up             0.0.0.0:80->80/tcp
```

### Probar el sistema:

1. **Abre el navegador**: http://localhost
2. **Regístrate** o usa usuarios de prueba:
   - Admin: `admin@vacations.com` / `admin123`
   - User: `user@vacations.com` / `user123`
3. **Como Admin**, ve a "Statistics" en el menú

---

## 🛑 Comandos Útiles

### Ver estado de servicios:
```bash
docker-compose ps
```

### Ver logs:
```bash
# Todos los servicios
docker-compose logs -f

# Solo Flask
docker-compose logs -f flask_backend

# Solo MySQL
docker-compose logs -f mysql
```

### Detener servicios:
```bash
docker-compose stop
```

### Iniciar servicios (después de detener):
```bash
docker-compose start
```

### Reiniciar servicios:
```bash
docker-compose restart
```

### Detener y eliminar todo (CUIDADO: borra datos):
```bash
docker-compose down -v
```

### Ver recursos usados:
```bash
docker stats
```

---

## 🔧 Troubleshooting

### Problema: "Puerto ya en uso"

Si el puerto 80 está ocupado (por Apache u otro servidor):

```bash
# Opción 1: Detener Apache (si lo tienes)
sudo apachectl stop

# Opción 2: Cambiar puerto en docker-compose.yml
# Edita la línea en react_frontend:
# ports:
#   - "8080:80"  # Ahora usa http://localhost:8080
```

Si el puerto 5003 está ocupado:

```bash
# Ver qué está usando el puerto
lsof -i :5003

# Matar el proceso (reemplaza PID con el número que muestra lsof)
kill -9 PID
```

### Problema: MySQL no se conecta

```bash
# Espera 30-60 segundos y verifica logs
docker-compose logs mysql | grep "ready for connections"

# Si aún no funciona, reinicia Flask
docker-compose restart flask_backend
```

### Problema: Cambios en código no se ven

```bash
# Rebuild las imágenes
docker-compose build
docker-compose up -d
```

### Problema: Docker Desktop no inicia

```bash
# Reinicia tu Mac
# O en Terminal:
killall Docker
open -a Docker
```

### Ver espacio usado por Docker:

```bash
docker system df
```

### Limpiar espacio (elimina imágenes no usadas):

```bash
docker system prune -a
```

---

## 🎓 Instalaciones Opcionales (NO necesarias para el proyecto)

### Si quieres instalar MySQL directamente (opcional):

```bash
# Con Homebrew
brew install mysql

# Iniciar MySQL
brew services start mysql

# Conectar
mysql -u root
```

### Si quieres instalar Python (opcional):

```bash
# Con Homebrew
brew install python@3.13
```

### Si quieres instalar Node.js (opcional):

```bash
# Con Homebrew
brew install node
```

**Pero recuerda**: ¡NO necesitas nada de esto! Docker tiene todo incluido.

---

## 📱 Accesos Directos Útiles en Mac

### Abrir Terminal rápidamente:
- `⌘ + Espacio`, escribe "Terminal", Enter

### Ver Docker Desktop:
- Click en el ícono de Docker (ballena) en la barra superior
- Puedes ver contenedores, imágenes, volúmenes, etc.

### Ver qué puertos están en uso:
```bash
lsof -i :80
lsof -i :5003
lsof -i :3306
```

---

## ✅ Checklist de Instalación

- [ ] Docker Desktop instalado
- [ ] Docker Desktop corriendo (ícono en barra superior)
- [ ] `docker --version` funciona en Terminal
- [ ] `docker-compose --version` funciona
- [ ] Navegado al directorio del proyecto
- [ ] `docker-compose up -d` ejecutado exitosamente
- [ ] Los 3 contenedores corriendo (`docker-compose ps`)
- [ ] Frontend accesible en http://localhost
- [ ] Backend accesible en http://localhost:5003
- [ ] Login funciona
- [ ] Dashboard de Statistics accesible (como Admin)

---

## 🎯 Próximos Pasos

Una vez que todo esté funcionando:

1. **Explora la aplicación** - Registra usuarios, crea vacaciones, da likes
2. **Ve el Dashboard** - Login como Admin y ve Statistics
3. **Experimenta con Docker** - Detén, inicia, ve logs
4. **Lee la documentación** - `PROJECT_III_README.md` tiene toda la info

---

## 💡 Tips para Mac

1. **Docker Desktop consume recursos**: Puedes ajustar memoria/CPU en:
   - Docker Desktop → Settings → Resources

2. **Iniciar Docker al arranque**: 
   - Docker Desktop → Settings → General → "Start Docker Desktop when you log in"

3. **Actualizar Docker**:
   - Docker Desktop → Check for Updates

4. **Si Docker se pone lento**:
   ```bash
   # Reinicia Docker
   # Click en Docker icon → Restart
   
   # O limpia recursos
   docker system prune -a
   ```

5. **Ver logs de Docker Desktop**:
   - Troubleshoot icon (bug) en Docker Desktop → View logs

---

## 🆘 Ayuda Adicional

**Docker no instala:**
- Verifica que tu macOS sea compatible (macOS 11 o superior)
- Asegúrate de tener al menos 4GB RAM disponibles

**Terminal dice "command not found":**
- Reinicia Terminal después de instalar Docker
- O cierra y abre Docker Desktop

**Permisos denegados:**
- Algunos comandos pueden necesitar `sudo`
- Docker Desktop debe tener permisos en System Preferences

**¿Necesitas más ayuda?**
- Docker Docs for Mac: https://docs.docker.com/desktop/mac/
- Docker Desktop Manual: https://docs.docker.com/desktop/

---

¡Estás listo para empezar! 🚀

