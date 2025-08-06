<template>
  <div class="home">
    <div class="card">
      <h1>🚀 Bienvenido a Viaje Galactico</h1>
      <p class="subtitle">Frontend Vue.js conectado a tu API de Spring Boot</p>
      
      <div class="features">
        <div class="feature">
          <h3>🎯 Backend</h3>
          <p>Spring Boot + Hibernate + Oracle</p>
          <p class="detail">Puerto: 8080</p>
        </div>
        
        <div class="feature">
          <h3>⚡ Frontend</h3>
          <p>Vue 3 + TypeScript + Vite</p>
          <p class="detail">Puerto: 3000</p>
        </div>
        
        <div class="feature">
          <h3>🗄️ Base de Datos</h3>
          <p>Oracle Database</p>
          <p class="detail">IP: 34.72.15.145:1521</p>
        </div>
      </div>

      <div class="actions">
        <router-link to="/test" class="btn">
          Probar API
        </router-link>
        <router-link to="/health" class="btn">
          Verificar Estado
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
// Vista de inicio
</script>

<style scoped>
.home {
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
  font-size: 1.1rem;
}

.features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.feature {
  text-align: center;
  padding: 1.5rem;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.feature h3 {
  color: #333;
  margin-bottom: 0.5rem;
}

.feature p {
  color: #666;
  margin-bottom: 0.25rem;
}

.feature .detail {
  font-size: 0.9rem;
  color: #888;
  font-family: monospace;
}

.actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

.btn {
  text-decoration: none;
  display: inline-block;
}
</style> 