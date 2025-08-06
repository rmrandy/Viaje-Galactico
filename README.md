# 🚀 Viaje Galactico - Full Stack

Proyecto completo con Backend Spring Boot + Frontend Vue.js

## 📋 Arquitectura

```
Viaje-Galactico/
├── back/           # Backend Spring Boot + Hibernate + Oracle
├── front/          # Frontend Vue.js + TypeScript + Vite
├── detect-config.py # Script Python para detección automática
├── auto-start.sh   # Script de inicio automático
├── start-both.sh   # Script para inicio manual
└── start-auto.sh   # Script generado automáticamente
```

## 🎯 Tecnologías

### Backend
- **Spring Boot** - Framework Java
- **Hibernate** - ORM para base de datos
- **Oracle Database** - Base de datos hosteada
- **Maven** - Gestión de dependencias

### Frontend
- **Vue 3** - Framework JavaScript
- **TypeScript** - Tipado estático
- **Vite** - Build tool y dev server
- **Axios** - Cliente HTTP

## 🚀 Inicio Rápido

### Opción 1: Detección Automática (Recomendado)
```bash
# Detecta IP y puertos automáticamente e inicia los servicios
./auto-start.sh
```

### Opción 2: Script Maestro (Manual)
```bash
# Inicia tanto backend como frontend con configuración interactiva
./start-both.sh
```

### Opción 2: Inicio Individual

#### Backend
```bash
cd back
./start.sh
```

#### Frontend
```bash
cd front
./start.sh
```

## ⚙️ Configuración

### 🎯 Detección Automática

El sistema puede detectar automáticamente:
- **IP local** del sistema
- **Puertos disponibles** para backend y frontend
- **Configuración óptima** para ambos servicios

```bash
# Ejecutar detección automática
python3 detect-config.py

# O usar el script wrapper
./auto-start.sh
```

### Variables de Entorno

#### Backend (application.properties)
- `SERVER_PORT` - Puerto del servidor (default: 8080)
- `SERVER_ADDRESS` - Dirección IP (default: 0.0.0.0)

#### Frontend (.env)
- `VITE_FRONTEND_PORT` - Puerto del frontend (default: 3000)
- `VITE_FRONTEND_HOST` - Dirección IP (default: 0.0.0.0)
- `VITE_BACKEND_URL` - URL del backend

## 🌐 URLs por Defecto

- **Backend API**: http://localhost:8080/api
- **Frontend**: http://localhost:3000
- **Test API**: http://localhost:3000/test
- **Health Check**: http://localhost:3000/health

## 🗄️ Base de Datos

- **Tipo**: Oracle Database
- **Host**: 34.72.15.145
- **Puerto**: 1521
- **SID**: XE
- **Usuario**: admin
- **Contraseña**: 123

## 📁 Estructura del Proyecto

```
Viaje-Galactico/
├── back/
│   ├── src/
│   │   ├── main/
│   │   │   ├── java/com/viajegalactico/
│   │   │   │   ├── controller/     # Controladores REST
│   │   │   │   ├── model/          # Entidades JPA
│   │   │   │   ├── service/        # Lógica de negocio
│   │   │   │   └── repository/     # Repositorios
│   │   │   └── resources/
│   │   │       ├── application.properties
│   │   │       └── hibernate.cfg.xml
│   │   └── test/
│   ├── pom.xml
│   ├── start.sh
│   └── README.md
├── front/
│   ├── src/
│   │   ├── components/     # Componentes Vue
│   │   ├── views/          # Vistas/páginas
│   │   ├── services/       # Servicios de API
│   │   ├── stores/         # Estado global
│   │   ├── router/         # Configuración de rutas
│   │   ├── App.vue
│   │   └── main.ts
│   ├── package.json
│   ├── vite.config.ts
│   ├── start.sh
│   └── README.md
├── start-both.sh
└── README.md
```

## 🔧 Desarrollo

### Prerrequisitos
- **Java 11+**
- **Node.js 16+**
- **Maven 3.6+**
- **npm o yarn**

### Comandos Útiles

#### Backend
```bash
cd back
mvn clean compile          # Compilar
mvn spring-boot:run        # Ejecutar
mvn test                   # Ejecutar tests
```

#### Frontend
```bash
cd front
npm install                # Instalar dependencias
npm run dev                # Desarrollo
npm run build              # Construir producción
npm run preview            # Previsualizar build
```

## 🐛 Troubleshooting

### Puerto en uso
Si un puerto está ocupado, el script te permitirá elegir otro.

### CORS Issues
El proxy está configurado automáticamente en Vite para evitar problemas de CORS.

### Base de datos no disponible
Verifica que la base de datos Oracle esté accesible en 34.72.15.145:1521.

## 📝 Logs

- **Backend**: `backend.log`
- **Frontend**: `frontend.log`

Para ver logs en tiempo real:
```bash
tail -f backend.log
tail -f frontend.log
```

## 🎉 ¡Listo!

Una vez iniciados ambos servicios, podrás acceder a:
- 🌐 **Frontend**: http://tu-ip:puerto-frontend
- 🔗 **Backend API**: http://tu-ip:puerto-backend/api