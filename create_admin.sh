#!/bin/bash

# Script para crear usuario Admin

echo "🔐 Creando usuario Admin..."
echo ""
echo "Este script creará un usuario admin con:"
echo "Email: admin@vacations.com"
echo "Password: Admin123!"
echo ""

# Primero registramos el usuario normalmente usando la API
echo "📝 Registrando usuario..."
curl -X POST http://localhost:5004/register \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Admin",
    "last_name": "User",
    "email": "admin@vacations.com",
    "password": "Admin123!"
  }'

echo ""
echo ""

# Luego cambiamos el role_id a 1 (Admin) en la base de datos
echo "👑 Convirtiendo en Admin..."
docker compose exec -T mysql mysql -u vacations_user -pvacations_pass vacations_db -e \
  "UPDATE users SET role_id = 1 WHERE email = 'admin@vacations.com';"

echo ""
echo "✅ ¡Listo! Usuario Admin creado:"
echo "   Email: admin@vacations.com"
echo "   Password: Admin123!"
echo ""
echo "Ahora puedes:"
echo "1. Ir a http://localhost"
echo "2. Click en 'Login'"
echo "3. Usar las credenciales de arriba"
echo "4. ¡Verás el link de 'Statistics' en el navbar!"

