# Vacation Management System - Deployment Guide

## Part III - Docker & Cloud Deployment

Este documento describe cómo desplegar el sistema de gestión de vacaciones usando Docker y AWS Cloud.

---

## 📋 Requisitos Previos

- Docker Desktop instalado
- Docker Hub account
- AWS account con EC2 access
- Git instalado

---

## 🐳 Deployment Local con Docker

### 1. Preparación

Asegúrate de estar en el directorio raíz del proyecto:

```bash
cd project-III
```

### 2. Construir y Ejecutar con Docker Compose

```bash
# Construir todas las imágenes
docker-compose build

# Iniciar todos los servicios
docker-compose up -d

# Ver logs
docker-compose logs -f
```

### 3. Servicios Disponibles

- **Frontend (React)**: http://localhost:80
- **Backend API (Flask)**: http://localhost:5003
- **MySQL Database**: localhost:3306

### 4. Detener los Servicios

```bash
docker-compose down

# Para eliminar también los volúmenes (datos)
docker-compose down -v
```

---

## ☁️ Deployment en AWS Cloud

### Opción 1: Usando Docker Hub

#### Paso 1: Subir Imágenes a Docker Hub

```bash
# Login a Docker Hub
docker login

# Tag las imágenes
docker tag project-iii-flask_backend:latest YOUR_DOCKERHUB_USERNAME/vacations-flask:latest
docker tag project-iii-react_frontend:latest YOUR_DOCKERHUB_USERNAME/vacations-react:latest

# Push a Docker Hub
docker push YOUR_DOCKERHUB_USERNAME/vacations-flask:latest
docker push YOUR_DOCKERHUB_USERNAME/vacations-react:latest
```

#### Paso 2: Configurar EC2 Instance

1. **Crear EC2 Instance:**
   - AMI: Amazon Linux 2 o Ubuntu 22.04
   - Instance Type: t2.medium (mínimo)
   - Security Group: Abrir puertos 80, 443, 5003, 3306, 22

2. **Conectar via SSH:**
   ```bash
   ssh -i your-key.pem ec2-user@your-ec2-ip
   ```

3. **Instalar Docker en EC2:**
   ```bash
   # Para Amazon Linux 2
   sudo yum update -y
   sudo yum install docker -y
   sudo service docker start
   sudo usermod -a -G docker ec2-user
   
   # Instalar Docker Compose
   sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
   sudo chmod +x /usr/local/bin/docker-compose
   
   # Logout y login nuevamente para aplicar cambios
   exit
   ```

4. **Clonar el Proyecto:**
   ```bash
   git clone <your-repo-url>
   cd project-III
   ```

5. **Actualizar docker-compose.yml para usar imágenes de Docker Hub:**
   
   Reemplazar las secciones `build:` con `image:`:
   
   ```yaml
   flask_backend:
     image: YOUR_DOCKERHUB_USERNAME/vacations-flask:latest
     # ... resto de configuración
   
   react_frontend:
     image: YOUR_DOCKERHUB_USERNAME/vacations-react:latest
     # ... resto de configuración
   ```

6. **Iniciar los Servicios:**
   ```bash
   docker-compose up -d
   ```

#### Paso 3: Configurar el Frontend para AWS

Actualizar la API URL en React:

```javascript
// src/api/api.js
export const API_URL = "http://YOUR_EC2_PUBLIC_IP:5003";
```

Reconstruir y pushear la imagen actualizada.

---

### Opción 2: Usando AWS ECR (Elastic Container Registry)

#### Paso 1: Crear Repositorios en ECR

```bash
# Instalar AWS CLI
pip install awscli

# Configurar credenciales
aws configure

# Crear repositorios
aws ecr create-repository --repository-name vacations-flask --region us-east-1
aws ecr create-repository --repository-name vacations-react --region us-east-1
```

#### Paso 2: Push Imágenes a ECR

```bash
# Login a ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com

# Tag imágenes
docker tag project-iii-flask_backend:latest YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/vacations-flask:latest
docker tag project-iii-react_frontend:latest YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/vacations-react:latest

# Push imágenes
docker push YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/vacations-flask:latest
docker push YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/vacations-react:latest
```

---

## 🔧 Configuración de Base de Datos

### MySQL en Docker

La configuración de MySQL está incluida en el `docker-compose.yml`. Las credenciales por defecto son:

- **Host**: mysql (en Docker network) o localhost:3306
- **User**: vacations_user
- **Password**: vacations_pass
- **Database**: vacations_db

### Opción: Usar AWS RDS

Para producción, se recomienda usar AWS RDS:

1. Crear RDS MySQL instance
2. Actualizar variables de entorno en docker-compose.yml:
   ```yaml
   environment:
     DB_HOST: your-rds-endpoint.rds.amazonaws.com
     DB_USER: admin
     DB_PASSWORD: your-secure-password
     DB_NAME: vacations_db
   ```

---

## 📊 Verificación de Deployment

1. **Verificar servicios corriendo:**
   ```bash
   docker-compose ps
   ```

2. **Verificar logs:**
   ```bash
   docker-compose logs flask_backend
   docker-compose logs react_frontend
   ```

3. **Probar endpoints:**
   ```bash
   # Health check
   curl http://localhost:5003/
   
   # Frontend
   curl http://localhost:80
   ```

---

## 🔒 Seguridad en Producción

1. **Variables de Entorno:**
   - Usar archivos `.env` para credenciales
   - No commitear credenciales en Git

2. **HTTPS:**
   - Configurar SSL/TLS certificates
   - Usar AWS Certificate Manager + Application Load Balancer

3. **Database:**
   - Cambiar contraseñas por defecto
   - Restringir acceso a puertos de DB

---

## 📝 Troubleshooting

### Error de Conexión a MySQL

```bash
# Verificar que MySQL esté corriendo
docker-compose ps mysql

# Ver logs de MySQL
docker-compose logs mysql

# Esperar a que MySQL esté completamente inicializado
docker-compose restart flask_backend
```

### Frontend no puede conectar con Backend

1. Verificar que API_URL esté correctamente configurado
2. Verificar CORS en Flask
3. Verificar security groups en AWS

### Imágenes no se cargan

```bash
# Verificar volumen de imágenes
docker-compose exec flask_backend ls -la /app/images
```

---

## 🎯 Comandos Útiles

```bash
# Ver todos los contenedores
docker ps -a

# Ver imágenes
docker images

# Limpiar sistema Docker
docker system prune -a

# Rebuild solo un servicio
docker-compose build flask_backend
docker-compose up -d flask_backend

# Acceder al shell de un contenedor
docker-compose exec flask_backend bash
docker-compose exec mysql mysql -u root -p
```

---

## 📦 Estructura Final del Proyecto

```
project-III/
├── docker-compose.yml
├── DEPLOYMENT.md
├── README.md
├── vacation-app-part-I-main/     # Flask Backend
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── requirements.txt
│   ├── app.py
│   ├── db_config.py
│   ├── models/
│   ├── controllers/
│   └── routes/
└── react-app/my-app-v3-token/    # React Frontend
    ├── Dockerfile
    ├── .dockerignore
    ├── package.json
    └── src/
```

---

## ✅ Checklist de Deployment

- [ ] Docker Desktop instalado
- [ ] Todas las imágenes construidas localmente
- [ ] Docker Compose funciona localmente
- [ ] Imágenes pusheadas a Docker Hub o ECR
- [ ] EC2 instance creada y configurada
- [ ] Security groups configurados
- [ ] Docker instalado en EC2
- [ ] Servicios corriendo en EC2
- [ ] Base de datos inicializada
- [ ] Frontend accesible desde navegador
- [ ] API endpoints funcionando
- [ ] Statistics dashboard accesible para admin

---

## 🌟 Próximos Pasos

1. Configurar CI/CD pipeline
2. Implementar monitoring (CloudWatch, Prometheus)
3. Setup backup automático de base de datos
4. Implementar rate limiting
5. Agregar caching (Redis)

