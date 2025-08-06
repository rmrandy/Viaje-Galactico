#!/bin/bash
# Script generado automáticamente con la configuración detectada

echo "🚀 Iniciando Viaje Galactico con configuración automática"
echo "========================================================"
echo "📍 IP: 192.168.0.15"
echo "🔌 Backend Puerto: 8080"
echo "⚡ Frontend Puerto: 3000"
echo ""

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
export SERVER_PORT=8080
export SERVER_ADDRESS=192.168.0.15

# Iniciar backend en background
mvn spring-boot:run > ../backend.log 2>&1 &
BACKEND_PID=$!

echo "⏳ Esperando que el backend inicie..."
sleep 10

echo "⚡ Iniciando Frontend..."
cd ../front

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
echo "   🔗 Backend API:  http://192.168.0.15:8080/api"
echo "   🌐 Frontend:     http://192.168.0.15:3000"
echo "   🧪 Test API:     http://192.168.0.15:3000/test"
echo "   🏥 Health Check: http://192.168.0.15:3000/health"
echo ""
echo "📋 Logs:"
echo "   📄 Backend:  tail -f backend.log"
echo "   📄 Frontend: tail -f frontend.log"
echo ""
echo "🛑 Presiona Ctrl+C para detener ambos servicios"
echo ""

# Mantener el script corriendo
wait
