<template>
  <div class="test">
    <div class="card">
      <h1>🧪 Test de API</h1>
      <p class="subtitle">Prueba la conexión con tu backend Spring Boot</p>

      <div class="test-section">
        <button @click="testAPI" :disabled="loading" class="btn">
          <span v-if="loading" class="loading"></span>
          {{ loading ? 'Probando...' : 'Probar API' }}
        </button>

        <div v-if="result" class="result">
          <h3>Resultado:</h3>
          <pre>{{ JSON.stringify(result, null, 2) }}</pre>
        </div>

        <div v-if="error" class="error">
          <h3>Error:</h3>
          <p>{{ error }}</p>
        </div>
      </div>

      <div class="info">
        <h3>📡 Información de conexión:</h3>
        <ul>
          <li><strong>Backend:</strong> http://localhost:8080</li>
          <li><strong>Endpoint:</strong> /api/test</li>
          <li><strong>Método:</strong> GET</li>
          <li><strong>Proxy:</strong> Configurado en Vite</li>
        </ul>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { apiService, type TestResponse } from '@/services/api'

const loading = ref(false)
const result = ref<TestResponse | null>(null)
const error = ref<string | null>(null)

const testAPI = async () => {
  loading.value = true
  error.value = null
  result.value = null

  try {
    const response = await apiService.test()
    result.value = response
  } catch (err: any) {
    error.value = err.message || 'Error desconocido'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.test {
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

.test-section {
  margin-bottom: 2rem;
  text-align: center;
}

.result {
  margin-top: 1rem;
  text-align: left;
}

.result h3 {
  color: #333;
  margin-bottom: 0.5rem;
}

.result pre {
  background: #f5f5f5;
  padding: 1rem;
  border-radius: 8px;
  overflow-x: auto;
  font-size: 0.9rem;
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