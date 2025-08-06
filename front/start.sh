#!/bin/bash

# Script para iniciar el frontend con configuración personalizable
echo "⚡ Iniciando Frontend Viaje Galactico..."

# Obtener IP local
LOCAL_IP=$(ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | head -n 1)
echo "📍 IP local detectada: $LOCAL_IP"

# Configuración por defecto
DEFAULT_FRONTEND_PORT=3000
DEFAULT_BACKEND_PORT=8080
DEFAULT_ADDRESS="0.0.0.0"

# Solicitar puerto del frontend
echo -n "🔌 Puerto para el frontend (default: $DEFAULT_FRONTEND_PORT): "
read FRONTEND_PORT
FRONTEND_PORT=${FRONTEND_PORT:-$DEFAULT_FRONTEND_PORT}

# Solicitar puerto del backend
echo -n "🔌 Puerto del backend (default: $DEFAULT_BACKEND_PORT): "
read BACKEND_PORT
BACKEND_PORT=${BACKEND_PORT:-$DEFAULT_BACKEND_PORT}

# Solicitar dirección
echo -n "🌐 Dirección IP (default: $DEFAULT_ADDRESS): "
read ADDRESS
ADDRESS=${ADDRESS:-$DEFAULT_ADDRESS}

echo ""
echo "⚙️  Configuración:"
echo "   📡 Frontend Puerto: $FRONTEND_PORT"
echo "   🔌 Backend Puerto: $BACKEND_PORT"
echo "   🌐 Dirección: $ADDRESS"
echo "   🔗 Backend URL: http://$ADDRESS:$BACKEND_PORT"
echo ""

# Crear archivo .env temporal
cat > .env << EOF
VITE_FRONTEND_PORT=$FRONTEND_PORT
VITE_FRONTEND_HOST=$ADDRESS
VITE_BACKEND_URL=http://$ADDRESS:$BACKEND_PORT
EOF

echo "🚀 Iniciando Vue.js..."
echo "📡 Frontend URL: http://$ADDRESS:$FRONTEND_PORT"
echo "🔗 Backend API: http://$ADDRESS:$BACKEND_PORT/api"
echo ""

# Instalar dependencias si no existen
if [ ! -d "node_modules" ]; then
    echo "📦 Instalando dependencias..."
    npm install
fi

# Iniciar Vue.js
npm run dev 