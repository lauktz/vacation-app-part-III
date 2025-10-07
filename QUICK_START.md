# ⚡ Quick Start - Fast Evaluation Guide

## 🚀 Run the Project (3 steps):

### 1️⃣ Start Docker Compose
```bash
docker compose up -d
```

### 2️⃣ Wait 60 seconds (while MySQL initializes)

### 3️⃣ Open in browser
🌐 **http://localhost**

---

## 👤 Admin Credentials

To test all features (including statistics):

- **Email**: `laura-admin@johnbryce.com`
- **Password**: `@dmin!77`

---

## ✅ Features to Test

### As Admin (laura-admin@johnbryce.com):

1. **Login** → Use credentials above
2. **Vacations** → See "Add Vacation", "Edit", "Delete" buttons
3. **Add Vacation** → Create new vacation
4. **Edit Vacation** → Edit existing vacation
5. **Delete Vacation** → Delete vacation
6. **Statistics** (NEW Part III) → View dashboard with:
   - Total users
   - Total likes
   - Total vacations
   - Past/ongoing/future vacations
   - Popular destinations ranking

### As Regular User:

Register or use: `ckent@gmail.com` / `password123`

- View vacations
- Like/unlike ❤️
- View "About"

---

## 🔌 Statistics APIs (Part III)

### Using Postman or cURL:

**1. Login to get token:**
```bash
curl -X POST http://localhost:5004/login \
  -H "Content-Type: application/json" \
  -d '{"email":"laura-admin@johnbryce.com","password":"@dmin!77"}'
```

**2. Copy the `token` from response**

**3. Test statistics endpoints:**

```bash
# Vacations by period
curl http://localhost:5004/api/statistics/vacations \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"

# Total users
curl http://localhost:5004/api/statistics/users \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"

# Total likes
curl http://localhost:5004/api/statistics/likes \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"

# Likes per destination
curl http://localhost:5004/api/statistics/likes-per-destination \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## 🗄️ Verify MySQL Database

### Using MySQL Workbench:

- **Host**: `127.0.0.1`
- **Port**: `3307`
- **User**: `root`
- **Password**: `root`
- **Database**: `vacations_db`

### From terminal:
```bash
docker compose exec mysql mysql -uroot -proot vacations_db -e "SHOW TABLES;"
```

You should see 5 tables: `users`, `vacations`, `likes`, `countries`, `roles`

---

## 🛑 Stop the System

```bash
docker compose stop
```

To restart:
```bash
docker compose start
```

---

## 📊 Part III Requirements Summary - Completed

### Backend (Flask):
- ✅ Migrated to MySQL
- ✅ 4 Statistics endpoints (Admin only)
- ✅ JWT Authentication
- ✅ Dockerized

### Frontend (React):
- ✅ Statistics Page (Admin only)
- ✅ Dashboard with charts and metrics
- ✅ Dockerized with Nginx

### DevOps:
- ✅ Working Docker Compose
- ✅ Containerized MySQL
- ✅ Data persistence
- ✅ Database export included

---

## 🐛 If Something Fails:

```bash
# Restart everything from scratch
docker compose down
docker compose up -d

# Wait 60 seconds and reload http://localhost
```

---

**Ready for evaluation! 🎉**
