#!/usr/bin/env python3
"""
Script para configurar múltiples instancias del sistema
"""

import json
import os
import sys
from typing import Dict, List

def create_scale_config(num_backends: int = 2, num_frontends: int = 2) -> Dict:
    """Crea configuración para múltiples instancias"""
    
    base_backend_port = 8080
    base_frontend_port = 3000
    local_ip = "0.0.0.0"  # O detectar automáticamente
    
    config = {
        "instances": {
            "backends": [],
            "frontends": []
        },
        "load_balancer": {
            "backend_urls": [],
            "frontend_urls": []
        }
    }
    
    # Configurar backends
    for i in range(num_backends):
        port = base_backend_port + i
        backend_config = {
            "id": f"backend-{i+1}",
            "port": port,
            "url": f"http://{local_ip}:{port}",
            "api_url": f"http://{local_ip}:{port}/api"
        }
        config["instances"]["backends"].append(backend_config)
        config["load_balancer"]["backend_urls"].append(backend_config["api_url"])
    
    # Configurar frontends
    for i in range(num_frontends):
        port = base_frontend_port + i
        # Cada frontend se conecta a un backend específico
        backend_index = i % num_backends
        backend_url = config["instances"]["backends"][backend_index]["url"]
        
        frontend_config = {
            "id": f"frontend-{i+1}",
            "port": port,
            "url": f"http://{local_ip}:{port}",
            "backend_url": backend_url,
            "api_url": f"{backend_url}/api"
        }
        config["instances"]["frontends"].append(frontend_config)
        config["load_balancer"]["frontend_urls"].append(frontend_config["url"])
    
    return config

def create_start_scripts(config: Dict):
    """Crea scripts de inicio para cada instancia"""
    
    # Script para iniciar todos los backends
    backend_script = """#!/bin/bash
# Script para iniciar múltiples backends

echo "🚀 Iniciando múltiples instancias de Backend"
echo "============================================"

"""
    
    for backend in config["instances"]["backends"]:
        backend_script += f"""
echo "🚀 Iniciando {backend['id']} en puerto {backend['port']}..."
cd back
export SERVER_PORT={backend['port']}
export SERVER_ADDRESS=0.0.0.0

# Iniciar backend en background
mvn spring-boot:run > ../backend-{backend['port']}.log 2>&1 &
echo "✅ {backend['id']} iniciado en {backend['url']}"
cd ..
"""
    
    backend_script += """
echo ""
echo "🎉 Todos los backends iniciados"
echo "📋 Logs disponibles:"
"""
    
    for backend in config["instances"]["backends"]:
        backend_script += f"echo "   📄 {backend['id']}: tail -f backend-{backend['port']}.log"\n"
    
    with open("start-backends.sh", 'w') as f:
        f.write(backend_script)
    os.chmod("start-backends.sh", 0o755)
    
    # Script para iniciar todos los frontends
    frontend_script = """#!/bin/bash
# Script para iniciar múltiples frontends

echo "⚡ Iniciando múltiples instancias de Frontend"
echo "============================================="

"""
    
    for frontend in config["instances"]["frontends"]:
        frontend_script += f"""
echo "⚡ Iniciando {frontend['id']} en puerto {frontend['port']}..."
cd front

# Crear .env específico para esta instancia
cat > .env << EOF
VITE_FRONTEND_PORT={frontend['port']}
VITE_FRONTEND_HOST=0.0.0.0
VITE_BACKEND_URL={frontend['backend_url']}
VITE_API_URL={frontend['api_url']}
EOF

# Instalar dependencias si no existen
if [ ! -d "node_modules" ]; then
    echo "📦 Instalando dependencias..."
    npm install
fi

# Iniciar frontend en background
npm run dev > ../frontend-{frontend['port']}.log 2>&1 &
echo "✅ {frontend['id']} iniciado en {frontend['url']}"
cd ..
"""
    
    frontend_script += """
echo ""
echo "🎉 Todos los frontends iniciados"
echo "📋 Logs disponibles:"
"""
    
    for frontend in config["instances"]["frontends"]:
        frontend_script += f"echo "   📄 {frontend['id']}: tail -f frontend-{frontend['port']}.log"\n"
    
    with open("start-frontends.sh", 'w') as f:
        f.write(frontend_script)
    os.chmod("start-frontends.sh", 0o755)

def create_load_balancer_config(config: Dict):
    """Crea configuración para load balancer"""
    
    lb_config = {
        "nginx": {
            "backends": [],
            "frontends": []
        }
    }
    
    # Configuración para backends
    for backend in config["instances"]["backends"]:
        lb_config["nginx"]["backends"].append({
            "server": f"{backend['url'].replace('http://', '')}",
            "weight": 1
        })
    
    # Configuración para frontends
    for frontend in config["instances"]["frontends"]:
        lb_config["nginx"]["frontends"].append({
            "server": f"{frontend['url'].replace('http://', '')}",
            "weight": 1
        })
    
    # Crear archivo de configuración de nginx
    nginx_config = """# Configuración de Nginx para Viaje Galactico
upstream backend_cluster {
"""
    
    for backend in config["instances"]["backends"]:
        nginx_config += f"    server {backend['url'].replace('http://', '')};\n"
    
    nginx_config += """}

upstream frontend_cluster {
"""
    
    for frontend in config["instances"]["frontends"]:
        nginx_config += f"    server {frontend['url'].replace('http://', '')};\n"
    
    nginx_config += """}

server {
    listen 80;
    server_name localhost;

    # Load balancing para APIs
    location /api/ {
        proxy_pass http://backend_cluster;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Load balancing para frontend
    location / {
        proxy_pass http://frontend_cluster;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
"""
    
    with open("nginx.conf", 'w') as f:
        f.write(nginx_config)
    
    # Guardar configuración completa
    with open("scale-config.json", 'w') as f:
        json.dump(config, f, indent=2)
    
    with open("load-balancer-config.json", 'w') as f:
        json.dump(lb_config, f, indent=2)

def main():
    """Función principal"""
    print("🚀 Viaje Galactico - Configuración de Escalabilidad")
    print("=" * 55)
    
    # Solicitar configuración
    try:
        num_backends = int(input("🔌 Número de instancias de Backend (default: 2): ") or "2")
        num_frontends = int(input("⚡ Número de instancias de Frontend (default: 2): ") or "2")
    except ValueError:
        print("❌ Error: Ingresa números válidos")
        sys.exit(1)
    
    print(f"\n🎯 Configurando {num_backends} backends y {num_frontends} frontends...")
    
    # Crear configuración
    config = create_scale_config(num_backends, num_frontends)
    
    # Crear scripts
    create_start_scripts(config)
    
    # Crear configuración de load balancer
    create_load_balancer_config(config)
    
    print("\n✅ Configuración de escalabilidad completada!")
    print("\n📋 Archivos creados:")
    print("   📄 scale-config.json - Configuración de instancias")
    print("   📄 load-balancer-config.json - Configuración de load balancer")
    print("   📄 nginx.conf - Configuración de Nginx")
    print("   📄 start-backends.sh - Script para iniciar backends")
    print("   📄 start-frontends.sh - Script para iniciar frontends")
    
    print("\n🚀 Para iniciar todas las instancias:")
    print("   ./start-backends.sh")
    print("   ./start-frontends.sh")
    
    print("\n🌐 URLs disponibles:")
    for backend in config["instances"]["backends"]:
        print(f"   🔗 {backend['id']}: {backend['url']}")
    for frontend in config["instances"]["frontends"]:
        print(f"   🌐 {frontend['id']}: {frontend['url']}")

if __name__ == "__main__":
    main() 