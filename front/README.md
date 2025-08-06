# Viaje Galactico Frontend

Frontend Vue.js para conectar con el backend Spring Boot.

## 🚀 Tecnologías

- **Vue 3** - Framework de JavaScript
- **TypeScript** - Tipado estático
- **Vite** - Build tool y dev server
- **Vue Router** - Enrutamiento
- **Pinia** - Estado global
- **Axios** - Cliente HTTP

## 📦 Instalación

```bash
# Instalar dependencias
npm install

# Ejecutar en modo desarrollo
```bash
# Opción 1: Script interactivo (recomendado)
./start.sh

# Opción 2: Comando directo
npm run dev
```

# Construir para producción
npm run build

# Previsualizar build de producción
npm run preview
```

## 🌐 Puertos

- **Frontend**: http://localhost:3000
- **Backend**: http://localhost:8080 (proxy configurado)

## 📁 Estructura

```
front/
├── src/
│   ├── components/     # Componentes reutilizables
│   ├── views/         # Vistas/páginas
│   ├── stores/        # Estado global (Pinia)
│   ├── services/      # Servicios de API
│   ├── types/         # Tipos TypeScript
│   ├── router/        # Configuración de rutas
│   ├── App.vue        # Componente principal
│   ├── main.ts        # Punto de entrada
│   └── style.css      # Estilos globales
├── public/            # Archivos estáticos
├── index.html         # HTML principal
├── package.json       # Dependencias
├── vite.config.ts     # Configuración de Vite
└── tsconfig.json      # Configuración TypeScript
```

## 🔗 Endpoints

- **Inicio**: `/` - Página principal
- **Test API**: `/test` - Probar conexión con backend
- **Health Check**: `/health` - Estado del sistema

## ⚙️ Configuración

### Proxy API
El proxy está configurado en `vite.config.ts` para redirigir `/api/*` a `http://localhost:8080/api/*`.

### Variables de entorno
Puedes crear un archivo `.env` para configuraciones:

```env
VITE_API_URL=http://localhost:8080
```

## 🎨 Características

- ✅ Diseño responsive
- ✅ Tema espacial/galáctico
- ✅ Conexión con API REST
- ✅ Manejo de errores
- ✅ Loading states
- ✅ TypeScript completo
- ✅ Proxy configurado

## 🚀 Desarrollo

1. **Inicia el backend** (puerto 8080):
   ```bash
   cd ../back
   mvn spring-boot:run
   ```

2. **Inicia el frontend** (puerto 3000):
   ```bash
   npm run dev
   ```

3. **Abre el navegador**: http://localhost:3000 