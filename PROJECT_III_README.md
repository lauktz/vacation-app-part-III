# Vacation Management System - Part III
## Full Stack Web Development Project with Docker & Cloud Deployment

---

## 📌 Descripción del Proyecto

Sistema completo de gestión de vacaciones desarrollado con:
- **Backend**: Flask (Python)
- **Frontend**: React + Vite + Material-UI
- **Database**: MySQL
- **Containerization**: Docker & Docker Compose
- **Cloud**: AWS EC2 (preparado para deployment)

### Características Principales

✅ **Autenticación y Autorización**
- Registro de usuarios
- Login con JWT tokens
- Roles: Admin y Usuario Regular

✅ **Gestión de Vacaciones**
- CRUD completo de vacaciones (solo Admin)
- Visualización de vacaciones por timeline (pasadas, actuales, futuras)
- Upload de imágenes
- Filtrado por países

✅ **Sistema de Likes**
- Usuarios pueden dar like/unlike a vacaciones
- Contador de likes en tiempo real
- Persistencia en base de datos

✅ **Dashboard de Estadísticas (NUEVO - Part III)**
- Estadísticas de vacaciones (pasadas/actuales/futuras)
- Total de usuarios en el sistema
- Total de likes
- Distribución de likes por destino
- Solo accesible para Admins

✅ **Dockerización Completa**
- MySQL container
- Flask API container
- React frontend container
- Docker Compose orchestration
- Listo para deployment en AWS

---

## 🏗️ Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────┐
│                     AWS Cloud / Local                    │
│                                                          │
│  ┌──────────────┐    ┌──────────────┐    ┌───────────┐│
│  │              │    │              │    │           ││
│  │   React      │───▶│   Flask      │───▶│  MySQL    ││
│  │   Frontend   │    │   Backend    │    │  Database ││
│  │   (Port 80)  │    │  (Port 5003) │    │(Port 3306)││
│  │              │    │              │    │           ││
│  └──────────────┘    └──────────────┘    └───────────┘│
│        │                    │                    │      │
│        └────────────────────┴────────────────────┘      │
│                    Docker Network                       │
└─────────────────────────────────────────────────────────┘
```

---

## 📂 Estructura del Proyecto

```
project-III/
├── docker-compose.yml                  # Orquestación de todos los servicios
├── DEPLOYMENT.md                       # Guía de deployment a AWS
├── DOCKER_SETUP.md                     # Guía rápida de Docker
├── DATABASE_EXPORT.md                  # Instrucciones de DB export/import
├── PROJECT_III_README.md               # Este archivo
│
├── vacation-app-part-I-main/           # Backend Flask
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── requirements.txt
│   ├── app.py
│   ├── db_config.py                    # Configuración MySQL
│   ├── auth_decorator.py
│   ├── models/
│   │   ├── user_model.py
│   │   ├── role_model.py
│   │   ├── vacation_model.py
│   │   ├── country_model.py
│   │   └── like_model.py
│   ├── controllers/
│   │   ├── user_controller.py
│   │   ├── vacation_controller.py
│   │   ├── like_controller.py
│   │   └── statistics_controller.py   # NUEVO - Estadísticas
│   ├── routes/
│   │   ├── user_routes.py
│   │   ├── vacation_routes.py
│   │   ├── like_routes.py
│   │   ├── countries_route.py
│   │   └── statistics_routes.py       # NUEVO - Rutas de stats
│   └── images/                         # Imágenes de vacaciones
│
└── react-app/my-app-v3-token/          # Frontend React
    ├── Dockerfile
    ├── .dockerignore
    ├── package.json
    ├── vite.config.js
    └── src/
        ├── App.jsx
        ├── main.jsx
        ├── components/
        │   ├── Login/
        │   ├── Register/
        │   └── NavBar/
        ├── pages/
        │   ├── Home.jsx
        │   ├── About.jsx
        │   ├── Vacations.jsx
        │   ├── AddVacation.jsx
        │   ├── EditVacation.jsx
        │   └── Statistics.jsx          # NUEVO - Dashboard
        ├── api/
        │   ├── api.js
        │   ├── apiVacations.js
        │   ├── apiLikes.js
        │   └── apiStatistics.js        # NUEVO - API Stats
        └── contexts/
            └── Context.jsx
```

---

## 🚀 Quick Start

### Prerequisitos

- Docker Desktop instalado
- Git
- Puerto 80, 5003, y 3306 disponibles

### Instalación y Ejecución

```bash
# 1. Clonar el repositorio
git clone <repository-url>
cd project-III

# 2. Iniciar todos los servicios con Docker Compose
docker-compose up -d

# 3. Esperar a que MySQL inicialice (30-60 segundos)
docker-compose logs -f mysql

# 4. Verificar que todos los servicios estén corriendo
docker-compose ps

# 5. Acceder a la aplicación
# Frontend: http://localhost
# Backend API: http://localhost:5003
```

### Usuarios de Prueba

El sistema crea automáticamente los siguientes usuarios:

**Admin**
- Email: `admin@vacations.com`
- Password: `admin123`

**Usuario Regular**
- Email: `user@vacations.com`
- Password: `user123`

---

## 📊 Nuevas Funcionalidades - Part III

### 1. Endpoints de Estadísticas (Backend)

**GET** `/api/statistics/vacations`
```json
{
  "past_vacations": 12,
  "on_going_vacations": 7,
  "future_vacations": 15
}
```

**GET** `/api/statistics/users`
```json
{
  "total_users": 37
}
```

**GET** `/api/statistics/likes`
```json
{
  "total_likes": 84
}
```

**GET** `/api/statistics/likes-per-destination`
```json
[
  { "destination": "Rome", "likes": 8 },
  { "destination": "Barcelona", "likes": 5 }
]
```

**Nota**: Todos los endpoints de estadísticas requieren autenticación de Admin.

### 2. Dashboard de Estadísticas (Frontend)

Accesible en `/statistics` (solo para usuarios Admin)

**Características:**
- 📊 Cards con métricas principales (usuarios, likes, vacaciones)
- 📈 Distribución temporal de vacaciones (pasadas/actuales/futuras)
- 🏆 Tabla de destinos más populares con ranking
- 🎨 Diseño moderno con Material-UI
- 📱 Responsive design

### 3. Migración a MySQL

- ✅ Configuración centralizada en `db_config.py`
- ✅ Connection pooling para mejor performance
- ✅ Soporte para variables de entorno
- ✅ Migrados todos los modelos de SQLite a MySQL
- ✅ Sintaxis SQL actualizada (AUTO_INCREMENT, VARCHAR, etc.)

### 4. Dockerización

**Backend (Flask)**
- Python 3.13 slim image
- Dependencies instaladas desde requirements.txt
- Puerto 5003 expuesto
- Volumen para imágenes

**Frontend (React)**
- Multi-stage build (Node + Nginx)
- Build optimizado con Vite
- Nginx para servir archivos estáticos
- SPA routing configurado

**Base de Datos (MySQL)**
- MySQL 8.0 oficial
- Volumen persistente para datos
- Healthcheck configurado
- Variables de entorno para credenciales

**Orchestration**
- Docker Compose con 3 servicios
- Red privada para comunicación interna
- Depends_on para orden de inicio
- Volúmenes nombrados para persistencia

---

## 🔧 Configuración

### Variables de Entorno

Crear archivo `.env` (opcional):

```env
# Database
DB_HOST=mysql
DB_USER=vacations_user
DB_PASSWORD=vacations_pass
DB_NAME=vacations_db
DB_PORT=3306

# Flask
FLASK_ENV=production
SECRET_KEY=your_secret_key_change_in_production

# React (build time)
VITE_API_URL=http://localhost:5003
```

### Configuración de MySQL

Por defecto:
- **Host**: localhost (en Docker: mysql)
- **Port**: 3306
- **Database**: vacations_db
- **User**: vacations_user
- **Password**: vacations_pass

---

## 📖 Documentación Adicional

- **[DEPLOYMENT.md](./DEPLOYMENT.md)** - Guía completa para deployment en AWS
- **[DOCKER_SETUP.md](./DOCKER_SETUP.md)** - Referencia rápida de Docker
- **[DATABASE_EXPORT.md](./DATABASE_EXPORT.md)** - Manejo de base de datos

---

## 🧪 Testing

### Verificar Backend

```bash
# Health check
curl http://localhost:5003/

# Login
curl -X POST http://localhost:5003/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@vacations.com","password":"admin123"}'

# Get statistics (requiere token)
curl http://localhost:5003/api/statistics/vacations \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Verificar Frontend

Abrir navegador en `http://localhost`

### Verificar Base de Datos

```bash
docker-compose exec mysql mysql -u vacations_user -pvacations_pass vacations_db -e "SHOW TABLES;"
```

---

## 🛠️ Comandos Útiles

```bash
# Ver logs de todos los servicios
docker-compose logs -f

# Rebuild y reiniciar un servicio
docker-compose build flask_backend
docker-compose up -d flask_backend

# Detener todos los servicios
docker-compose down

# Detener y eliminar volúmenes (CUIDADO: borra datos)
docker-compose down -v

# Backup de base de datos
docker-compose exec mysql mysqldump -u vacations_user -pvacations_pass vacations_db > backup.sql

# Restore de base de datos
docker-compose exec -T mysql mysql -u vacations_user -pvacations_pass vacations_db < backup.sql
```

---

## 📦 Preparación para Entrega

### Estructura de Carpetas para Submission

```
submission/
├── Database/
│   └── vacations_db_export.sql
├── Flask/
│   └── (todo el contenido de vacation-app-part-I-main/)
├── React/
│   └── (todo el contenido de react-app/my-app-v3-token/)
├── docker-compose.yml
├── DEPLOYMENT.md
└── README.md
```

### Checklist Pre-Entrega

- [ ] Eliminar carpetas venv/
- [ ] Eliminar carpetas node_modules/
- [ ] Eliminar archivos .db de SQLite
- [ ] Incluir requirements.txt actualizado
- [ ] Incluir package.json
- [ ] Export de base de datos MySQL incluido
- [ ] Todos los Dockerfiles incluidos
- [ ] docker-compose.yml incluido
- [ ] Documentación completa

### Generar Export de DB

```bash
# Iniciar servicios
docker-compose up -d

# Esperar inicialización
sleep 30

# Exportar
mkdir -p Database
docker-compose exec mysql mysqldump -u vacations_user -pvacations_pass vacations_db > Database/vacations_db_export.sql
```

---

## 🌟 Características Técnicas Destacadas

### Backend
- ✅ RESTful API con Flask
- ✅ JWT Authentication
- ✅ Role-based authorization
- ✅ Password hashing (Werkzeug)
- ✅ File upload handling
- ✅ CORS configurado
- ✅ MySQL connection pooling
- ✅ Error handling

### Frontend
- ✅ React 18 + Vite
- ✅ Material-UI components
- ✅ React Router v6
- ✅ Context API para state management
- ✅ Protected routes
- ✅ Responsive design
- ✅ Form validation
- ✅ Image upload

### Database
- ✅ MySQL 8.0
- ✅ Normalized schema
- ✅ Foreign key constraints
- ✅ Indexes on frequent queries
- ✅ ON DELETE CASCADE

### DevOps
- ✅ Docker multi-stage builds
- ✅ Docker Compose orchestration
- ✅ Environment variables
- ✅ Volume persistence
- ✅ Health checks
- ✅ Network isolation
- ✅ Ready for CI/CD

---

## 🐛 Troubleshooting

Ver [DOCKER_SETUP.md](./DOCKER_SETUP.md#-problemas-comunes) para soluciones a problemas comunes.

---

## 👥 Créditos

Desarrollado como Proyecto Part III para el curso de Full Stack Web Development.

---

## 📄 Licencia

Este proyecto es para fines educativos.

---

## 📞 Soporte

Para problemas o preguntas:
1. Revisar la documentación en los archivos MD
2. Verificar logs con `docker-compose logs`
3. Consultar Docker documentation

---

**¡Proyecto completado exitosamente! 🎉**

