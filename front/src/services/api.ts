import axios from 'axios'

// Configuración base de axios con detección automática
const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '/api', // Usa la URL detectada automáticamente
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Interceptor para manejar errores
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('Error en la API:', error)
    return Promise.reject(error)
  }
)

// Tipos para las respuestas
export interface TestResponse {
  mensaje: string
  timestamp: string
  estado: string
  puerto: string
}

export interface HealthResponse {
  status: string
  database: string
  timestamp: string
}

// Servicios de la API
export const apiService = {
  // Test endpoint
  async test(): Promise<TestResponse> {
    const response = await api.get('/test')
    return response.data
  },

  // Health endpoint
  async health(): Promise<HealthResponse> {
    const response = await api.get('/health')
    return response.data
  }
}

export default api 