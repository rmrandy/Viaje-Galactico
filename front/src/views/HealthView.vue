<template>
  <div class="health">
    <div class="card">
      <h1>🏥 Health Check</h1>
      <p class="subtitle">Verifica el estado de tu backend y base de datos</p>

      <div class="health-section">
        <button @click="checkHealth" :disabled="loading" class="btn">
          <span v-if="loading" class="loading"></span>
          {{ loading ? 'Verificando...' : 'Verificar Estado' }}
        </button>

        <div v-if="result" class="result">
          <h3>Estado del Sistema:</h3>
          <div class="status-grid">
            <div class="status-item">
              <span class="status-label">Status:</span>
              <span class="status-value" :class="result.status.toLowerCase()">
                {{ result.status }}
              </span>
            </div>
            <div class="status-item">
              <span class="status-label">Database:</span>
              <span class="status-value">{{ result.database }}</span>
            </div>
            <div class="status-item">
              <span class="status-label">Timestamp:</span>
              <span class="status-value">{{ formatTimestamp(result.timestamp) }}</span>
            </div>
          </div>
        </div>

        <div v-if="error" class="error">
          <h3>Error:</h3>
          <p>{{ error }}</p>
        </div>
      </div>

      <div class="info">
        <h3>🔍 Información del Health Check:</h3>
        <ul>
          <li><strong>Backend:</strong> http://localhost:8080</li>
          <li><strong>Endpoint:</strong> /api/health</li>
          <li><strong>Base de Datos:</strong> Oracle (34.72.15.145:1521)</li>
          <li><strong>Verificación:</strong> Estado del servidor y conexión DB</li>
        </ul>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { apiService, type HealthResponse } from '@/services/api'

const loading = ref(false)
const result = ref<HealthResponse | null>(null)
const error = ref<string | null>(null)

const checkHealth = async () => {
  loading.value = true
  error.value = null
  result.value = null

  try {
    const response = await apiService.health()
    result.value = response
  } catch (err: any) {
    error.value = err.message || 'Error desconocido'
  } finally {
    loading.value = false
  }
}

const formatTimestamp = (timestamp: string) => {
  return new Date(timestamp).toLocaleString('es-ES')
}
</script>

<style scoped>
.health {
  max-width: 800px;
  margin: 0 auto;
}

h1 {
  color: #333;
  margin-bottom: 0.5rem;
  text-align: center;
}

.subtitle {
  text-align: center;
  color: #666;
  margin-bottom: 2rem;
}

.health-section {
  margin-bottom: 2rem;
  text-align: center;
}

.result {
  margin-top: 1rem;
  text-align: left;
}

.result h3 {
  color: #333;
  margin-bottom: 1rem;
}

.status-grid {
  display: grid;
  gap: 1rem;
  background: #f5f5f5;
  padding: 1.5rem;
  border-radius: 8px;
}

.status-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.5rem 0;
  border-bottom: 1px solid #ddd;
}

.status-item:last-child {
  border-bottom: none;
}

.status-label {
  font-weight: bold;
  color: #333;
}

.status-value {
  padding: 0.25rem 0.75rem;
  border-radius: 4px;
  font-family: monospace;
  font-weight: bold;
}

.status-value.up {
  background: #d4edda;
  color: #155724;
}

.status-value.down {
  background: #f8d7da;
  color: #721c24;
}

.info {
  background: rgba(255, 255, 255, 0.1);
  padding: 1.5rem;
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.info h3 {
  color: #333;
  margin-bottom: 1rem;
}

.info ul {
  list-style: none;
  padding: 0;
}

.info li {
  margin-bottom: 0.5rem;
  color: #666;
}

.info strong {
  color: #333;
}
</style> 