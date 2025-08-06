#!/bin/bash

# Script maestro para iniciar Backend y Frontend
echo "🚀 Iniciando Viaje Galactico - Backend y Frontend"
echo "=================================================="

# Obtener IP local
LOCAL_IP=$(ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | head -n 1)
echo "📍 IP local detectada: $LOCAL_IP"

# Configuración por defecto
DEFAULT_BACKEND_PORT=8080
DEFAULT_FRONTEND_PORT=3000
DEFAULT_ADDRESS="0.0.0.0"

echo ""
echo "⚙️  Configuración del sistema:"
echo ""

# Solicitar puerto del backend
echo -n "🔌 Puerto para el backend (default: $DEFAULT_BACKEND_PORT): "
read BACKEND_PORT
BACKEND_PORT=${BACKEND_PORT:-$DEFAULT_BACKEND_PORT}

# Solicitar puerto del frontend
echo -n "🔌 Puerto para el frontend (default: $DEFAULT_FRONTEND_PORT): "
read FRONTEND_PORT
FRONTEND_PORT=${FRONTEND_PORT:-$DEFAULT_FRONTEND_PORT}

# Solicitar dirección
echo -n "🌐 Dirección IP (default: $DEFAULT_ADDRESS): "
read ADDRESS
ADDRESS=${ADDRESS:-$DEFAULT_ADDRESS}

echo ""
echo "🎯 Configuración final:"
echo "   📡 Backend:  http://$ADDRESS:$BACKEND_PORT"
echo "   ⚡ Frontend: http://$ADDRESS:$FRONTEND_PORT"
echo "   🗄️  Base de datos: Oracle (34.72.15.145:1521)"
echo ""

# Verificar que los puertos sean diferentes
if [ "$BACKEND_PORT" = "$FRONTEND_PORT" ]; then
    echo "❌ Error: Backend y Frontend no pueden usar el mismo puerto"
    exit 1
fi

# Función para limpiar procesos al salir
cleanup() {
    echo ""
    echo "🛑 Deteniendo servicios..."
    pkill -f "spring-boot:run"
    pkill -f "vite"
    echo "✅ Servicios detenidos"
    exit 0
}

# Capturar Ctrl+C
trap cleanup SIGINT

echo "🚀 Iniciando Backend..."
cd back
export SERVER_PORT=$BACKEND_PORT
export SERVER_ADDRESS=$ADDRESS

# Iniciar backend en background
mvn spring-boot:run > ../backend.log 2>&1 &
BACKEND_PID=$!

echo "⏳ Esperando que el backend inicie..."
sleep 10

echo "⚡ Iniciando Frontend..."
cd ../front

# Crear archivo .env para el frontend
cat > .env << EOF
VITE_FRONTEND_PORT=$FRONTEND_PORT
VITE_FRONTEND_HOST=$ADDRESS
VITE_BACKEND_URL=http://$ADDRESS:$BACKEND_PORT
EOF

# Instalar dependencias si no existen
if [ ! -d "node_modules" ]; then
    echo "📦 Instalando dependencias del frontend..."
    npm install
fi

# Iniciar frontend en background
npm run dev > ../frontend.log 2>&1 &
FRONTEND_PID=$!

echo ""
echo "🎉 ¡Sistemas iniciados exitosamente!"
echo ""
echo "📡 URLs disponibles:"
echo "   🔗 Backend API:  http://$ADDRESS:$BACKEND_PORT/api"
echo "   🌐 Frontend:     http://$ADDRESS:$FRONTEND_PORT"
echo "   🧪 Test API:     http://$ADDRESS:$FRONTEND_PORT/test"
echo "   🏥 Health Check: http://$ADDRESS:$FRONTEND_PORT/health"
echo ""
echo "📋 Logs:"
echo "   📄 Backend:  tail -f backend.log"
echo "   📄 Frontend: tail -f frontend.log"
echo ""
echo "🛑 Presiona Ctrl+C para detener ambos servicios"
echo ""

# Mantener el script corriendo
wait 