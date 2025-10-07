# 🏖️ Vacation Management System - Part III

Full Stack vacation management system built with Flask, React, and MySQL, fully dockerized and production-ready.

---

## 📋 Project Description

Full Stack system that allows:
- **Users**: Register, login, view available vacations, and like them
- **Administrators**: Manage vacations (create, edit, delete) and view detailed statistics
- **Database**: MySQL with persistent data
- **Deployment**: Fully containerized with Docker Compose

---

## 🏗️ Architecture

```
Docker Compose
├── MySQL (port 3307)        - Database
├── Flask (port 5004)        - REST API Backend
└── React (port 80)          - SPA Frontend
```

---

## 🚀 Installation and Execution

### Prerequisites

- **Docker Desktop** installed and running
- **Available ports**: 80, 5004, 3307

### Step 1: Clone or download the project

```bash
cd project-III
```

### Step 2: Start the entire system

```bash
docker compose up -d
```

This will start:
- MySQL with the `vacations_db` database
- Flask Backend at `http://localhost:5004`
- React Frontend at `http://localhost`

### Step 3: Wait for MySQL to be ready (30-60 seconds)

```bash
docker compose ps
```

Wait until all containers are `healthy` or `running`.

### Step 4: Open the application

🌐 **Frontend**: [http://localhost](http://localhost)

🔌 **Backend API**: [http://localhost:5004](http://localhost:5004)

---

## 👤 Test Users

### Admin User:
- **Email**: `laura-admin@johnbryce.com`
- **Password**: `@dmin!77`
- **Privileges**: View statistics, create/edit/delete vacations

### Regular Users:
- **Email**: `ckent@gmail.com` / **Password**: `password123`
- **Email**: `mrelephant@gmail.com` / **Password**: `password123`
- **Privileges**: View vacations, like them, edit profile

---

## 📊 New Features - Part III

### ✅ 1. Statistics API (Admin Only)

Implemented endpoints:
- `GET /api/statistics/vacations` - Past/ongoing/future vacations
- `GET /api/statistics/users` - Total registered users
- `GET /api/statistics/likes` - Total likes in the system
- `GET /api/statistics/likes-per-destination` - Like distribution by destination

**Security**: All endpoints require JWT token and Admin role.

### ✅ 2. Migration to MySQL

- Migrated from SQLite to MySQL 8.0
- Connection pooling for better performance
- Configuration via environment variables
- Data persistence with Docker Volumes

### ✅ 3. Statistics Dashboard (React)

Admin-exclusive page with:
- 📊 Key metrics (users, likes, vacations)
- 📈 Temporal vacation distribution
- 🏆 Most popular destinations ranking
- 🎨 Modern design with Material-UI

### ✅ 4. Complete Dockerization

- Dockerfile for Flask Backend
- Dockerfile for React Frontend (multi-stage build with Nginx)
- Docker Compose for orchestration
- Containerized MySQL with healthchecks
- Volumes for data and image persistence

---

## 📁 Project Structure

```
project-III/
├── docker-compose.yml               # Service orchestration
├── Database/
│   └── vacations_db_export.sql     # MySQL export with data
├── vacation-app-part-I-main/        # Flask Backend
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── app.py
│   ├── db_config.py                # MySQL configuration
│   ├── controllers/
│   │   ├── statistics_controller.py  # NEW - Statistics
│   │   ├── vacation_controller.py
│   │   ├── user_controller.py
│   │   └── like_controller.py
│   ├── routes/
│   │   ├── statistics_routes.py     # NEW - Stats routes
│   │   ├── vacation_routes.py
│   │   ├── user_routes.py
│   │   └── like_routes.py
│   ├── models/                      # All migrated to MySQL
│   └── images/                      # Vacation images
└── react-app/my-app-v3-token/       # React Frontend
    ├── Dockerfile
    ├── package.json
    ├── src/
    │   ├── pages/
    │   │   ├── Statistics.jsx       # NEW - Dashboard
    │   │   ├── Vacations.jsx
    │   │   ├── AddVacation.jsx
    │   │   ├── EditVacation.jsx
    │   │   ├── Home.jsx
    │   │   └── About.jsx
    │   ├── components/
    │   │   ├── Login/
    │   │   ├── Register/
    │   │   └── NavBar/
    │   └── api/
    │       ├── apiStatistics.js     # NEW - Statistics API
    │       ├── apiVacations.js
    │       ├── apiLikes.js
    │       └── api.js
    └── nginx.conf
```

---

## 🛠️ Useful Commands

### View container status:
```bash
docker compose ps
```

### View logs in real-time:
```bash
docker compose logs -f
```

### Stop everything (without deleting data):
```bash
docker compose stop
```

### Start again:
```bash
docker compose start
```

### Restart a specific service:
```bash
docker compose restart flask_backend
```

### Stop and remove containers (data persists):
```bash
docker compose down
```

### ⚠️ Delete EVERYTHING including data:
```bash
docker compose down -v
```

### Access MySQL from terminal:
```bash
docker compose exec mysql mysql -uroot -proot vacations_db
```

### Export database:
```bash
docker compose exec -T mysql mysqldump -uroot -proot vacations_db > backup.sql
```

### Import database:
```bash
docker compose exec -T mysql mysql -uroot -proot vacations_db < Database/vacations_db_export.sql
```

---

## 🔐 Security

- JWT tokens for authentication
- Bcrypt for password hashing
- CORS configured
- Admin endpoints protected with decorators
- Backend and frontend validation

---

## 🧪 Testing with Postman

Base URL: `http://localhost:5004`

### Public Endpoints:
```
GET  /                      - Health check
GET  /vacations            - List vacations
GET  /countries            - List countries
POST /register             - Register user
POST /login                - Login (get token)
```

### Protected Endpoints (require token):
```
# Vacations (Admin only)
POST   /vacations          - Create vacation
PUT    /vacations/:id      - Edit vacation
DELETE /vacations/:id      - Delete vacation

# Likes
POST   /likes              - Add like
DELETE /likes              - Remove like
GET    /likes/:user_id     - User's likes

# Statistics (Admin only)
GET /api/statistics/vacations
GET /api/statistics/users
GET /api/statistics/likes
GET /api/statistics/likes-per-destination
```

**Required header:**
```
Authorization: Bearer <your_jwt_token>
```

---

## 🗄️ Database

### Connection with MySQL Workbench:

- **Host**: `127.0.0.1`
- **Port**: `3307`
- **User**: `root`
- **Password**: `root`
- **Database**: `vacations_db`

### Tables:
- `users` - System users
- `roles` - Roles (Admin/User)
- `countries` - Available countries
- `vacations` - Vacations
- `likes` - User likes on vacations

---

## 🐛 Troubleshooting

### Containers won't start:
```bash
docker compose down
docker compose up -d
```

### Frontend shows connection error:
- Verify Flask is running: `curl http://localhost:5004/`
- Check logs: `docker compose logs flask_backend`

### MySQL won't accept connections:
- Wait 30-60 seconds after `docker compose up`
- Check healthcheck: `docker compose ps`

### Code changes don't reflect:
```bash
docker compose down
docker compose build --no-cache
docker compose up -d
```

### Port occupied (3307, 5004, or 80):
```bash
# See what process is using the port:
lsof -i :5004

# Kill the process or change port in docker-compose.yml
```

---

## 📦 For Project Submission

### Included files:
- ✅ `docker-compose.yml` - Orchestration
- ✅ `Database/vacations_db_export.sql` - Database with data
- ✅ Complete Flask project (no venv, no .db)
- ✅ Complete React project (no node_modules, no dist)
- ✅ `requirements.txt` - Python dependencies
- ✅ `package.json` - Node dependencies
- ✅ README with instructions

### To run from scratch:
```bash
# 1. Extract ZIP
unzip project-III.zip
cd project-III

# 2. Start system
docker compose up -d

# 3. Wait 60 seconds

# 4. Open http://localhost
```

---

## 👨‍💻 Developed by

**Laura Katz**  
John Bryce Academy - Full Stack Python Development  
Part III - Final Project

---

## 📝 License

Academic project - John Bryce Academy 2025

---

## 🎯 Features Checklist

### Backend (Flask)
- [x] Connects to MySQL
- [x] Login/Logout with JWT
- [x] Complete CRUD for vacations (Admin)
- [x] Like system
- [x] 4 Statistics endpoints (Admin only)
- [x] Authentication and authorization
- [x] Image upload and serving

### Frontend (React)
- [x] Home Page
- [x] Login/Register
- [x] Vacations Page (with likes)
- [x] Add/Edit Vacation (Admin)
- [x] Statistics Dashboard (Admin)
- [x] About Page
- [x] Navigation with routing
- [x] 404 Page Not Found

### Docker
- [x] Flask Dockerfile
- [x] React Dockerfile (multi-stage)
- [x] Docker Compose
- [x] Containerized MySQL
- [x] Data persistence
- [x] Healthchecks

### Documentation
- [x] Complete README
- [x] Installation instructions
- [x] Test users
- [x] Troubleshooting
- [x] Database export

---

**Project completed and ready for submission! 🎉**
