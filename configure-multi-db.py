#!/usr/bin/env python3
"""
Script para configurar múltiples bases de datos
"""

import json
import os
import sys

def create_multi_db_config():
    """Crea configuración para múltiples bases de datos"""
    
    print("🗄️  Configuración de Múltiples Bases de Datos")
    print("=" * 50)
    
    # Configuración por defecto
    config = {
        "oracle": {
            "enabled": True,
            "url": "jdbc:oracle:thin:@34.72.15.145:1521:XE",
            "username": "admin",
            "password": "123",
            "driver": "oracle.jdbc.driver.OracleDriver",
            "dialect": "org.hibernate.dialect.Oracle12cDialect"
        },
        "mysql": {
            "enabled": False,
            "url": "jdbc:mysql://localhost:3306/viaje_galactico_mysql?useSSL=false&serverTimezone=UTC",
            "username": "root",
            "password": "password",
            "driver": "com.mysql.cj.jdbc.Driver",
            "dialect": "org.hibernate.dialect.MySQL8Dialect"
        },
        "postgres": {
            "enabled": False,
            "url": "jdbc:postgresql://localhost:5432/viaje_galactico_postgres",
            "username": "postgres",
            "password": "password",
            "driver": "org.postgresql.Driver",
            "dialect": "org.hibernate.dialect.PostgreSQLDialect"
        }
    }
    
    print("Configuración actual:")
    for db_name, db_config in config.items():
        status = "✅ Habilitado" if db_config["enabled"] else "❌ Deshabilitado"
        print(f"   {db_name.upper()}: {status}")
    
    print("\n¿Deseas configurar MySQL? (y/n): ", end="")
    if input().lower() == 'y':
        config["mysql"]["enabled"] = True
        print("Ingresa la configuración de MySQL:")
        config["mysql"]["url"] = input("URL (default: jdbc:mysql://localhost:3306/viaje_galactico_mysql): ") or config["mysql"]["url"]
        config["mysql"]["username"] = input("Usuario (default: root): ") or config["mysql"]["username"]
        config["mysql"]["password"] = input("Contraseña: ") or config["mysql"]["password"]
    
    print("\n¿Deseas configurar PostgreSQL? (y/n): ", end="")
    if input().lower() == 'y':
        config["postgres"]["enabled"] = True
        print("Ingresa la configuración de PostgreSQL:")
        config["postgres"]["url"] = input("URL (default: jdbc:postgresql://localhost:5432/viaje_galactico_postgres): ") or config["postgres"]["url"]
        config["postgres"]["username"] = input("Usuario (default: postgres): ") or config["postgres"]["username"]
        config["postgres"]["password"] = input("Contraseña: ") or config["postgres"]["password"]
    
    return config

def update_application_properties(config):
    """Actualiza el archivo application.properties"""
    
    properties_file = "back/src/main/resources/application.properties"
    
    if not os.path.exists(properties_file):
        print(f"❌ Error: No se encontró {properties_file}")
        return False
    
    with open(properties_file, 'r') as f:
        content = f.read()
    
    # Reemplazar configuración de Oracle
    oracle_config = f"""# Oracle (Base de datos principal)
spring.datasource.oracle.url={config["oracle"]["url"]}
spring.datasource.oracle.username={config["oracle"]["username"]}
spring.datasource.oracle.password={config["oracle"]["password"]}
spring.datasource.oracle.driver-class-name={config["oracle"]["driver"]}"""
    
    # Buscar y reemplazar configuración de Oracle
    oracle_start = content.find("# Oracle (Base de datos principal)")
    if oracle_start != -1:
        oracle_end = content.find("# MySQL", oracle_start)
        if oracle_end == -1:
            oracle_end = content.find("# Configuración de JPA", oracle_start)
        
        if oracle_end != -1:
            content = content[:oracle_start] + oracle_config + "\n\n" + content[oracle_end:]
    
    # Configurar MySQL
    if config["mysql"]["enabled"]:
        mysql_config = f"""# MySQL (Base de datos secundaria)
spring.datasource.mysql.url={config["mysql"]["url"]}
spring.datasource.mysql.username={config["mysql"]["username"]}
spring.datasource.mysql.password={config["mysql"]["password"]}
spring.datasource.mysql.driver-class-name={config["mysql"]["driver"]}"""
        
        # Buscar configuración de MySQL comentada
        mysql_start = content.find("# MySQL (Base de datos secundaria)")
        if mysql_start != -1:
            mysql_end = content.find("# PostgreSQL", mysql_start)
            if mysql_end == -1:
                mysql_end = content.find("# Configuración de JPA", mysql_start)
            
            if mysql_end != -1:
                content = content[:mysql_start] + mysql_config + "\n\n" + content[mysql_end:]
    else:
        # Comentar MySQL
        content = content.replace("spring.datasource.mysql.url=", "#spring.datasource.mysql.url=")
        content = content.replace("spring.datasource.mysql.username=", "#spring.datasource.mysql.username=")
        content = content.replace("spring.datasource.mysql.password=", "#spring.datasource.mysql.password=")
        content = content.replace("spring.datasource.mysql.driver-class-name=", "#spring.datasource.mysql.driver-class-name=")
    
    # Configurar PostgreSQL
    if config["postgres"]["enabled"]:
        postgres_config = f"""# PostgreSQL (Base de datos terciaria)
spring.datasource.postgres.url={config["postgres"]["url"]}
spring.datasource.postgres.username={config["postgres"]["username"]}
spring.datasource.postgres.password={config["postgres"]["password"]}
spring.datasource.postgres.driver-class-name={config["postgres"]["driver"]}"""
        
        # Buscar configuración de PostgreSQL comentada
        postgres_start = content.find("# PostgreSQL (Base de datos terciaria)")
        if postgres_start != -1:
            postgres_end = content.find("# Configuración de JPA", postgres_start)
            
            if postgres_end != -1:
                content = content[:postgres_start] + postgres_config + "\n\n" + content[postgres_end:]
    else:
        # Comentar PostgreSQL
        content = content.replace("spring.datasource.postgres.url=", "#spring.datasource.postgres.url=")
        content = content.replace("spring.datasource.postgres.username=", "#spring.datasource.postgres.username=")
        content = content.replace("spring.datasource.postgres.password=", "#spring.datasource.postgres.password=")
        content = content.replace("spring.datasource.postgres.driver-class-name=", "#spring.datasource.postgres.driver-class-name=")
    
    with open(properties_file, 'w') as f:
        f.write(content)
    
    return True

def create_database_scripts(config):
    """Crea scripts SQL para inicializar las bases de datos"""
    
    # Script para MySQL
    if config["mysql"]["enabled"]:
        mysql_script = """-- Script de inicialización para MySQL
CREATE DATABASE IF NOT EXISTS viaje_galactico_mysql;
USE viaje_galactico_mysql;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    activo BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO usuarios (nombre, email) VALUES 
('Usuario Test', 'test@viajegalactico.com'),
('Admin', 'admin@viajegalactico.com');
"""
        
        with open("mysql-init.sql", 'w') as f:
            f.write(mysql_script)
        print("✅ Script MySQL creado: mysql-init.sql")
    
    # Script para PostgreSQL
    if config["postgres"]["enabled"]:
        postgres_script = """-- Script de inicialización para PostgreSQL
CREATE DATABASE viaje_galactico_postgres;

\\c viaje_galactico_postgres;

CREATE TABLE IF NOT EXISTS logs (
    id SERIAL PRIMARY KEY,
    mensaje TEXT NOT NULL,
    nivel VARCHAR(20) DEFAULT 'INFO',
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO logs (mensaje, nivel) VALUES 
('Sistema iniciado', 'INFO'),
('Base de datos configurada', 'INFO');
"""
        
        with open("postgres-init.sql", 'w') as f:
            f.write(postgres_script)
        print("✅ Script PostgreSQL creado: postgres-init.sql")

def main():
    """Función principal"""
    print("🚀 Viaje Galactico - Configuración de Múltiples Bases de Datos")
    print("=" * 65)
    
    # Crear configuración
    config = create_multi_db_config()
    
    # Guardar configuración
    with open("multi-db-config.json", 'w') as f:
        json.dump(config, f, indent=2)
    
    # Actualizar application.properties
    if update_application_properties(config):
        print("✅ application.properties actualizado")
    else:
        print("❌ Error al actualizar application.properties")
        return
    
    # Crear scripts de inicialización
    create_database_scripts(config)
    
    print("\n🎯 Configuración completada!")
    print("\n📋 Archivos creados:")
    print("   📄 multi-db-config.json - Configuración de bases de datos")
    
    enabled_dbs = [name for name, db_config in config.items() if db_config["enabled"]]
    print(f"\n🗄️  Bases de datos habilitadas: {', '.join(enabled_dbs)}")
    
    print("\n🔗 Endpoints disponibles:")
    print("   📊 GET /api/multi-db/data - Obtener datos de todas las DB")
    print("   💾 POST /api/multi-db/save - Guardar en múltiples DB")
    print("   🏥 GET /api/multi-db/health - Estado de todas las DB")
    print("   ⚙️  GET /api/multi-db/config - Configuración de DB")
    
    print("\n🚀 Para iniciar el sistema:")
    print("   ./auto-start.sh")

if __name__ == "__main__":
    main() 