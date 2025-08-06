#!/bin/bash

# Script para iniciar el backend con configuración personalizable
echo "🚀 Iniciando Backend Viaje Galactico..."

# Obtener IP local
LOCAL_IP=$(ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | head -n 1)
echo "📍 IP local detectada: $LOCAL_IP"

# Configuración por defecto
DEFAULT_PORT=8080
DEFAULT_ADDRESS="0.0.0.0"

# Solicitar puerto
echo -n "🔌 Puerto para el backend (default: $DEFAULT_PORT): "
read PORT
PORT=${PORT:-$DEFAULT_PORT}

# Solicitar dirección
echo -n "🌐 Dirección IP (default: $DEFAULT_ADDRESS): "
read ADDRESS
ADDRESS=${ADDRESS:-$DEFAULT_ADDRESS}

echo ""
echo "⚙️  Configuración:"
echo "   📡 Puerto: $PORT"
echo "   🌐 Dirección: $ADDRESS"
echo "   🗄️  Base de datos: Oracle (34.72.15.145:1521)"
echo ""

# Exportar variables de entorno
export SERVER_PORT=$PORT
export SERVER_ADDRESS=$ADDRESS

echo "🚀 Iniciando Spring Boot..."
echo "📡 URL: http://$ADDRESS:$PORT"
echo "🔗 API: http://$ADDRESS:$PORT/api"
echo ""

# Iniciar Spring Boot
mvn spring-boot:run 