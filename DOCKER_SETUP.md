# Docker Setup Guide - Quick Start

## 🚀 Inicio Rápido

### Opción 1: Docker Compose (Recomendado)

```bash
# 1. Clonar el repositorio
git clone <repository-url>
cd project-III

# 2. Iniciar todos los servicios
docker-compose up -d

# 3. Esperar a que MySQL inicialice (30-60 segundos)
docker-compose logs -f mysql

# 4. Acceder a la aplicación
# Frontend: http://localhost
# Backend API: http://localhost:5003
```

### Opción 2: Construir Manualmente

```bash
# MySQL
docker run -d \
  --name vacations_mysql \
  -e MYSQL_ROOT_PASSWORD=root \
  -e MYSQL_DATABASE=vacations_db \
  -e MYSQL_USER=vacations_user \
  -e MYSQL_PASSWORD=vacations_pass \
  -p 3306:3306 \
  mysql:8.0

# Flask Backend
cd vacation-app-part-I-main
docker build -t vacations-flask .
docker run -d \
  --name vacations_flask \
  --link vacations_mysql:mysql \
  -e DB_HOST=mysql \
  -e DB_USER=vacations_user \
  -e DB_PASSWORD=vacations_pass \
  -e DB_NAME=vacations_db \
  -p 5003:5003 \
  vacations-flask

# React Frontend
cd ../react-app/my-app-v3-token
docker build -t vacations-react .
docker run -d \
  --name vacations_react \
  -p 80:80 \
  vacations-react
```

---

## 📝 Comandos Importantes

### Ver Estado de Servicios
```bash
docker-compose ps
```

### Ver Logs
```bash
# Todos los servicios
docker-compose logs -f

# Solo un servicio
docker-compose logs -f flask_backend
```

### Reiniciar Servicios
```bash
# Todos
docker-compose restart

# Solo uno
docker-compose restart flask_backend
```

### Detener y Limpiar
```bash
# Detener
docker-compose down

# Detener y eliminar volúmenes (CUIDADO: borra datos)
docker-compose down -v
```

---

## 🔧 Configuración de Variables de Entorno

Crear archivo `.env` en la raíz del proyecto:

```env
# Database
DB_HOST=mysql
DB_USER=vacations_user
DB_PASSWORD=vacations_pass
DB_NAME=vacations_db
DB_PORT=3306

# Flask
FLASK_ENV=development
FLASK_DEBUG=True

# React (para build)
VITE_API_URL=http://localhost:5003
```

Actualizar `docker-compose.yml` para usar el archivo `.env`:

```yaml
services:
  flask_backend:
    env_file:
      - .env
```

---

## 🐙 Publicar en Docker Hub

### 1. Login a Docker Hub
```bash
docker login
```

### 2. Tag Imágenes
```bash
# Reemplazar YOUR_USERNAME con tu username de Docker Hub
docker tag project-iii-flask_backend YOUR_USERNAME/vacations-flask:latest
docker tag project-iii-react_frontend YOUR_USERNAME/vacations-react:latest
docker tag project-iii-flask_backend YOUR_USERNAME/vacations-flask:v1.0
docker tag project-iii-react_frontend YOUR_USERNAME/vacations-react:v1.0
```

### 3. Push Imágenes
```bash
docker push YOUR_USERNAME/vacations-flask:latest
docker push YOUR_USERNAME/vacations-react:latest
docker push YOUR_USERNAME/vacations-flask:v1.0
docker push YOUR_USERNAME/vacations-react:v1.0
```

### 4. Usar Imágenes de Docker Hub

Actualizar `docker-compose.yml`:

```yaml
services:
  flask_backend:
    image: YOUR_USERNAME/vacations-flask:latest
    # Comentar o eliminar la sección 'build:'
    
  react_frontend:
    image: YOUR_USERNAME/vacations-react:latest
    # Comentar o eliminar la sección 'build:'
```

---

## 🗄️ Acceso a MySQL

### Desde el Host
```bash
mysql -h 127.0.0.1 -P 3306 -u vacations_user -p
# Password: vacations_pass
```

### Desde Docker
```bash
docker-compose exec mysql mysql -u vacations_user -p vacations_db
```

### Backup de Base de Datos
```bash
# Export
docker-compose exec mysql mysqldump -u vacations_user -p vacations_db > backup.sql

# Import
docker-compose exec -T mysql mysql -u vacations_user -p vacations_db < backup.sql
```

---

## 🔍 Debugging

### Entrar al Contenedor
```bash
# Flask
docker-compose exec flask_backend bash

# MySQL
docker-compose exec mysql bash

# React (Alpine - usa sh en vez de bash)
docker-compose exec react_frontend sh
```

### Ver Archivos del Contenedor
```bash
# Ver estructura de archivos
docker-compose exec flask_backend ls -la

# Ver imágenes subidas
docker-compose exec flask_backend ls -la /app/images
```

### Revisar Conexión de Red
```bash
# Ver redes Docker
docker network ls

# Inspeccionar red
docker network inspect project-iii_vacations_network
```

---

## ⚠️ Problemas Comunes

### 1. MySQL no se conecta
**Problema**: `Can't connect to MySQL server`

**Solución**:
```bash
# Esperar a que MySQL termine de inicializar
docker-compose logs mysql | grep "ready for connections"

# Reiniciar Flask backend
docker-compose restart flask_backend
```

### 2. Puerto ya en uso
**Problema**: `port is already allocated`

**Solución**:
```bash
# Ver qué está usando el puerto
lsof -i :5003  # En Mac/Linux
netstat -ano | findstr :5003  # En Windows

# Cambiar el puerto en docker-compose.yml
ports:
  - "5004:5003"  # Mapear a otro puerto del host
```

### 3. Cambios en código no se reflejan
**Problema**: Cambios en código no aparecen en el contenedor

**Solución**:
```bash
# Rebuild la imagen
docker-compose build flask_backend
docker-compose up -d flask_backend

# O rebuild todo
docker-compose build
docker-compose up -d
```

### 4. Imágenes no se cargan en React
**Problema**: Imágenes devuelven 404

**Solución**:
```bash
# Verificar volumen
docker-compose exec flask_backend ls -la /app/images

# Verificar CORS en Flask
# app.py debe tener:
# CORS(app)
```

---

## 📊 Monitoreo

### Ver Uso de Recursos
```bash
docker stats
```

### Ver Espacio de Docker
```bash
docker system df
```

### Limpiar Espacio
```bash
# Eliminar imágenes no usadas
docker image prune -a

# Limpiar todo (CUIDADO)
docker system prune -a --volumes
```

---

## 🎓 Mejores Prácticas

1. **Siempre usar `.dockerignore`** para excluir node_modules, venv, etc.
2. **Multi-stage builds** para imágenes más pequeñas (ya implementado en React)
3. **Usar versiones específicas** en lugar de `latest` en producción
4. **Healthchecks** para asegurar que servicios estén listos
5. **Environment variables** para configuración sensible
6. **Volume mounts** para desarrollo (hot reload)
7. **Named volumes** para persistencia de datos

---

## 📚 Recursos Adicionales

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Docker Hub](https://hub.docker.com/)
- [Best Practices](https://docs.docker.com/develop/dev-best-practices/)

