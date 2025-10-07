# Database Export Instructions

## 📦 Exportar Base de Datos MySQL

### Opción 1: Desde Docker (Recomendado)

```bash
# 1. Asegúrate de que los servicios estén corriendo
docker-compose up -d

# 2. Exportar la base de datos
docker-compose exec mysql mysqldump -u vacations_user -pvacations_pass vacations_db > database/vacations_db_export.sql

# 3. Exportar con estructura y datos
docker-compose exec mysql mysqldump -u vacations_user -pvacations_pass --complete-insert --routines --triggers vacations_db > database/vacations_db_full_export.sql
```

### Opción 2: Desde MySQL Local

Si tienes MySQL instalado localmente:

```bash
# Exportar estructura y datos
mysqldump -h localhost -P 3306 -u vacations_user -p vacations_db > database/vacations_db_export.sql

# Exportar solo estructura
mysqldump -h localhost -P 3306 -u vacations_user -p --no-data vacations_db > database/vacations_db_schema.sql

# Exportar solo datos
mysqldump -h localhost -P 3306 -u vacations_user -p --no-create-info vacations_db > database/vacations_db_data.sql
```

---

## 📥 Importar Base de Datos

### En Docker

```bash
# Importar el archivo SQL
docker-compose exec -T mysql mysql -u vacations_user -pvacations_pass vacations_db < database/vacations_db_export.sql
```

### En MySQL Local

```bash
mysql -h localhost -P 3306 -u vacations_user -p vacations_db < database/vacations_db_export.sql
```

---

## 📋 Estructura de la Base de Datos

### Tablas del Sistema

1. **roles**
   - role_id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - role_description (VARCHAR)

2. **users**
   - user_id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - first_name (VARCHAR)
   - last_name (VARCHAR)
   - email (VARCHAR, UNIQUE)
   - password (VARCHAR) - Hashed
   - role_id (INT, FOREIGN KEY)

3. **countries**
   - country_id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - country_name (VARCHAR, UNIQUE)

4. **vacations**
   - vacation_id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - country_id (INT, FOREIGN KEY)
   - destination (VARCHAR)
   - description (TEXT)
   - start_date (DATE)
   - end_date (DATE)
   - price (DECIMAL)
   - image_filename (VARCHAR)

5. **likes**
   - user_id (INT, FOREIGN KEY)
   - vacation_id (INT, FOREIGN KEY)
   - PRIMARY KEY (user_id, vacation_id)

---

## 🔄 Script de Backup Automático

Crear archivo `backup.sh`:

```bash
#!/bin/bash

# Configuración
BACKUP_DIR="./database/backups"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="vacations_db_backup_${DATE}.sql"

# Crear directorio si no existe
mkdir -p $BACKUP_DIR

# Realizar backup
echo "Creando backup de la base de datos..."
docker-compose exec -T mysql mysqldump -u vacations_user -pvacations_pass vacations_db > "${BACKUP_DIR}/${BACKUP_FILE}"

# Comprimir
gzip "${BACKUP_DIR}/${BACKUP_FILE}"

echo "Backup completado: ${BACKUP_DIR}/${BACKUP_FILE}.gz"

# Limpiar backups antiguos (mantener últimos 7 días)
find $BACKUP_DIR -name "*.gz" -mtime +7 -delete

echo "Backups antiguos eliminados"
```

Hacer ejecutable:
```bash
chmod +x backup.sh
```

Ejecutar:
```bash
./backup.sh
```

---

## 📂 Estructura de Carpeta Database

```
database/
├── vacations_db_export.sql        # Export completo actual
├── vacations_db_schema.sql        # Solo estructura
├── vacations_db_data.sql          # Solo datos
├── seed_data.sql                  # Datos de prueba
└── backups/                       # Backups automáticos
    ├── vacations_db_backup_20240101_120000.sql.gz
    └── vacations_db_backup_20240102_120000.sql.gz
```

---

## 🧪 Datos de Prueba (Seed Data)

### Crear archivo seed_data.sql

```sql
-- Insertar roles
INSERT INTO roles (role_description) VALUES ('Admin'), ('User');

-- Insertar usuario admin (password: admin123)
INSERT INTO users (first_name, last_name, email, password, role_id) 
VALUES ('Admin', 'User', 'admin@vacations.com', 'pbkdf2:sha256:260000$hashed_password', 1);

-- Insertar usuario regular (password: user123)
INSERT INTO users (first_name, last_name, email, password, role_id) 
VALUES ('John', 'Doe', 'user@vacations.com', 'pbkdf2:sha256:260000$hashed_password', 2);

-- Insertar países
INSERT INTO countries (country_name) VALUES 
('Italy'), ('Spain'), ('France'), ('Greece'), ('Japan'),
('Argentina'), ('Brazil'), ('Mexico'), ('Portugal'), ('Thailand');

-- Insertar vacaciones de ejemplo
INSERT INTO vacations (country_id, destination, description, start_date, end_date, price, image_filename) VALUES
(1, 'Rome', 'Explore ancient ruins', '2024-06-01', '2024-06-10', 1500.00, 'rome.jpg'),
(2, 'Barcelona', 'Beach and culture', '2024-07-15', '2024-07-22', 1200.00, 'barcelona.jpg'),
(3, 'Paris', 'City of lights', '2024-08-01', '2024-08-08', 1800.00, 'paris.jpg');
```

Importar:
```bash
docker-compose exec -T mysql mysql -u vacations_user -pvacations_pass vacations_db < database/seed_data.sql
```

---

## ⚙️ Configuración para Entrega

### Para el proyecto de entrega, incluir:

1. **database/vacations_db_export.sql** - Export completo de la base de datos
2. **database/README.md** - Instrucciones de importación
3. **docker-compose.yml** - Configuración completa
4. **README.md** - Documentación principal

### Verificar antes de entregar:

```bash
# 1. Hacer backup completo
./backup.sh

# 2. Verificar que el export funciona
docker-compose exec -T mysql mysqldump -u vacations_user -pvacations_pass vacations_db > database/vacations_db_export.sql

# 3. Probar import en ambiente limpio
docker-compose down -v
docker-compose up -d
# Esperar a MySQL
sleep 30
docker-compose exec -T mysql mysql -u vacations_user -pvacations_pass vacations_db < database/vacations_db_export.sql

# 4. Verificar datos
docker-compose exec mysql mysql -u vacations_user -pvacations_pass -e "USE vacations_db; SHOW TABLES;"
```

---

## 📊 Comandos Útiles de MySQL

```bash
# Ver tablas
docker-compose exec mysql mysql -u vacations_user -pvacations_pass -e "USE vacations_db; SHOW TABLES;"

# Ver estructura de una tabla
docker-compose exec mysql mysql -u vacations_user -pvacations_pass -e "USE vacations_db; DESCRIBE users;"

# Contar registros
docker-compose exec mysql mysql -u vacations_user -pvacations_pass -e "USE vacations_db; SELECT COUNT(*) FROM users;"

# Ver datos de una tabla
docker-compose exec mysql mysql -u vacations_user -pvacations_pass -e "USE vacations_db; SELECT * FROM users;"
```

