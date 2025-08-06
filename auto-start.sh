#!/bin/bash

# Script wrapper para detección automática e inicio de servicios

echo "🚀 Viaje Galactico - Inicio Automático"
echo "======================================"

# Verificar si Python está disponible
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 no está instalado"
    echo "💡 Instala Python 3 para continuar"
    exit 1
fi

# Ejecutar detección de configuración
echo "🔍 Ejecutando detección automática..."
python3 detect-config.py

if [ $? -ne 0 ]; then
    echo "❌ Error en la detección de configuración"
    exit 1
fi

echo ""
echo "🎯 ¿Deseas iniciar los servicios ahora? (y/n)"
read -r response

if [[ "$response" =~ ^[Yy]$ ]]; then
    echo ""
    echo "🚀 Iniciando servicios..."
    ./start-auto.sh
else
    echo ""
    echo "📋 Para iniciar los servicios más tarde, ejecuta:"
    echo "   ./start-auto.sh"
    echo ""
    echo "📄 Configuración guardada en: network-config.json"
fi 