# Viaje Galactico Backend

Proyecto backend básico con Hibernate y Maven.

## Configuración

### Dependencias incluidas:
- Hibernate Core 5.6.15.Final
- Oracle JDBC Driver 21.9.0.0
- H2 Database (para desarrollo)
- SLF4J y Logback para logging

### Estructura del proyecto:
```
back/
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── com/viajegalactico/
│   │   │       ├── HibernateUtil.java
│   │   │       └── TestConexion.java
│   │   └── resources/
│   │       └── hibernate.cfg.xml
│   └── test/
└── pom.xml
```

## Uso

### 1. Compilar el proyecto:
```bash
mvn clean compile
```

### 2. Ejecutar el servidor backend:
```bash
# Opción 1: Script interactivo (recomendado)
./start.sh

# Opción 2: Comando directo
mvn spring-boot:run
```

### 3. Probar la conexión:
```bash
curl http://localhost:8080/api/test
curl http://localhost:8080/api/health
```

### 4. Para cambiar configuración:
1. Edita `src/main/resources/application.properties`
2. Modifica la URL de conexión a Oracle
3. Cambia credenciales si es necesario
4. Ajusta el puerto del servidor si lo necesitas

## Configuración de Base de Datos

### H2 (Desarrollo):
- Base de datos en memoria
- No requiere instalación
- Ideal para pruebas

### Oracle (Producción):
- Base de datos Oracle hosteada
- IP: 34.72.15.145
- Puerto: 1521
- SID: XE
- Cambiar dialecto a `Oracle12cDialect`
- Configurar credenciales de conexión

## Próximos pasos:
- Crear entidades (modelos)
- Implementar DAOs
- Agregar servicios
- Configurar endpoints REST 