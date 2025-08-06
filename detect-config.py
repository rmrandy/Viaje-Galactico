#!/usr/bin/env python3
"""
Script para detectar configuración automática de red y puertos
"""

import socket
import subprocess
import json
import os
import sys
from typing import Dict, List, Optional

def get_local_ip() -> str:
    """Obtiene la IP local del sistema"""
    try:
        # Conectar a un servidor externo para obtener la IP local
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            return local_ip
    except Exception:
        # Fallback: obtener todas las IPs locales
        try:
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
            return local_ip
        except Exception:
            return "127.0.0.1"

def is_port_available(port: int) -> bool:
    """Verifica si un puerto está disponible"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(("", port))
            return True
    except OSError:
        return False

def find_available_port(start_port: int, max_attempts: int = 10) -> Optional[int]:
    """Encuentra un puerto disponible empezando desde start_port"""
    for i in range(max_attempts):
        port = start_port + i
        if is_port_available(port):
            return port
    return None

def detect_network_config() -> Dict:
    """Detecta la configuración de red automáticamente"""
    print("🔍 Detectando configuración de red...")
    
    # Obtener IP local
    local_ip = get_local_ip()
    print(f"📍 IP local detectada: {local_ip}")
    
    # Encontrar puertos disponibles
    backend_port = find_available_port(8080)
    frontend_port = find_available_port(3000)
    
    # Si el puerto por defecto no está disponible, buscar alternativas
    if not backend_port:
        backend_port = find_available_port(8081, 20)
    if not frontend_port:
        frontend_port = find_available_port(3001, 20)
    
    if not backend_port or not frontend_port:
        print("❌ No se pudieron encontrar puertos disponibles")
        sys.exit(1)
    
    config = {
        "local_ip": local_ip,
        "backend_port": backend_port,
        "frontend_port": frontend_port,
        "backend_url": f"http://{local_ip}:{backend_port}",
        "frontend_url": f"http://{local_ip}:{frontend_port}",
        "api_url": f"http://{local_ip}:{backend_port}/api"
    }
    
    print("✅ Configuración detectada:")
    print(f"   🌐 IP: {local_ip}")
    print(f"   🔌 Backend Puerto: {backend_port}")
    print(f"   ⚡ Frontend Puerto: {frontend_port}")
    print(f"   🔗 Backend URL: {config['backend_url']}")
    print(f"   🌐 Frontend URL: {config['frontend_url']}")
    
    return config

def save_config(config: Dict, filename: str = "network-config.json"):
    """Guarda la configuración en un archivo JSON"""
    with open(filename, 'w') as f:
        json.dump(config, f, indent=2)
    print(f"💾 Configuración guardada en: {filename}")

def update_backend_config(config: Dict):
    """Actualiza la configuración del backend"""
    print("🔧 Actualizando configuración del backend...")
    
    # Actualizar application.properties
    properties_file = "back/src/main/resources/application.properties"
    if os.path.exists(properties_file):
        with open(properties_file, 'r') as f:
            content = f.read()
        
        # Reemplazar configuración del servidor
        content = content.replace(
            "server.port=${SERVER_PORT:8080}",
            f"server.port={config['backend_port']}"
        )
        content = content.replace(
            "server.address=${SERVER_ADDRESS:0.0.0.0}",
            f"server.address={config['local_ip']}"
        )
        
        with open(properties_file, 'w') as f:
            f.write(content)
        
        print(f"✅ Backend configurado: {config['backend_url']}")

def update_frontend_config(config: Dict):
    """Actualiza la configuración del frontend"""
    print("🔧 Actualizando configuración del frontend...")
    
    # Crear archivo .env para el frontend
    env_content = f"""# Configuración automática detectada
VITE_FRONTEND_PORT={config['frontend_port']}
VITE_FRONTEND_HOST={config['local_ip']}
VITE_BACKEND_URL={config['backend_url']}
VITE_API_URL={config['api_url']}
"""
    
    env_file = "front/.env"
    with open(env_file, 'w') as f:
        f.write(env_content)
    
    print(f"✅ Frontend configurado: {config['frontend_url']}")

def create_start_script(config: Dict):
    """Crea un script de inicio con la configuración detectada"""
    script_content = f"""#!/bin/bash
# Script generado automáticamente con la configuración detectada

echo "🚀 Iniciando Viaje Galactico con configuración automática"
echo "========================================================"
echo "📍 IP: {config['local_ip']}"
echo "🔌 Backend Puerto: {config['backend_port']}"
echo "⚡ Frontend Puerto: {config['frontend_port']}"
echo ""

# Función para limpiar procesos al salir
cleanup() {{
    echo ""
    echo "🛑 Deteniendo servicios..."
    pkill -f "spring-boot:run"
    pkill -f "vite"
    echo "✅ Servicios detenidos"
    exit 0
}}

# Capturar Ctrl+C
trap cleanup SIGINT

echo "🚀 Iniciando Backend..."
cd back
export SERVER_PORT={config['backend_port']}
export SERVER_ADDRESS={config['local_ip']}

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
echo "   🔗 Backend API:  {config['api_url']}"
echo "   🌐 Frontend:     {config['frontend_url']}"
echo "   🧪 Test API:     {config['frontend_url']}/test"
echo "   🏥 Health Check: {config['frontend_url']}/health"
echo ""
echo "📋 Logs:"
echo "   📄 Backend:  tail -f backend.log"
echo "   📄 Frontend: tail -f frontend.log"
echo ""
echo "🛑 Presiona Ctrl+C para detener ambos servicios"
echo ""

# Mantener el script corriendo
wait
"""
    
    with open("start-auto.sh", 'w') as f:
        f.write(script_content)
    
    # Hacer el script ejecutable
    os.chmod("start-auto.sh", 0o755)
    print("✅ Script de inicio creado: start-auto.sh")

def main():
    """Función principal"""
    print("🚀 Viaje Galactico - Detector de Configuración")
    print("=" * 50)
    
    # Detectar configuración
    config = detect_network_config()
    
    # Guardar configuración
    save_config(config)
    
    # Actualizar configuraciones
    update_backend_config(config)
    update_frontend_config(config)
    
    # Crear script de inicio
    create_start_script(config)
    
    print("\n🎯 Configuración completada!")
    print("📋 Para iniciar los servicios:")
    print("   ./start-auto.sh")
    print("\n📄 Configuración guardada en: network-config.json")

if __name__ == "__main__":
    main() 