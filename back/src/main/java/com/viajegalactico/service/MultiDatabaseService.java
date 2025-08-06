package com.viajegalactico.service;

import com.viajegalactico.repository.OracleRepository;
import com.viajegalactico.repository.MySQLRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
public class MultiDatabaseService {

    @Autowired
    private OracleRepository oracleRepository;

    @Autowired
    private MySQLRepository mysqlRepository;

    /**
     * Obtiene datos de múltiples bases de datos
     */
    public Map<String, Object> getDataFromAllDatabases() {
        Map<String, Object> result = new HashMap<>();
        
        try {
            // Datos de Oracle
            List<Map<String, Object>> naves = oracleRepository.getNavesEspaciales();
            int totalNaves = oracleRepository.getTotalNaves();
            
            result.put("oracle", Map.of(
                "naves_espaciales", naves,
                "total_naves", totalNaves,
                "database_type", "Oracle"
            ));
        } catch (Exception e) {
            result.put("oracle", Map.of(
                "error", "No se pudo conectar a Oracle: " + e.getMessage(),
                "database_type", "Oracle"
            ));
        }

        try {
            // Datos de MySQL (si está configurado)
            List<Map<String, Object>> usuarios = mysqlRepository.getUsuarios();
            int totalUsuarios = mysqlRepository.getTotalUsuarios();
            
            result.put("mysql", Map.of(
                "usuarios", usuarios,
                "total_usuarios", totalUsuarios,
                "database_type", "MySQL"
            ));
        } catch (Exception e) {
            result.put("mysql", Map.of(
                "error", "MySQL no configurado o no disponible: " + e.getMessage(),
                "database_type", "MySQL"
            ));
        }

        return result;
    }

    /**
     * Guarda datos en múltiples bases de datos
     */
    @Transactional
    public Map<String, String> saveDataToAllDatabases(String naveNombre, String naveModelo, 
                                                     String usuarioNombre, String usuarioEmail) {
        Map<String, String> result = new HashMap<>();
        
        try {
            // Guardar en Oracle
            oracleRepository.saveNaveEspacial(naveNombre, naveModelo);
            result.put("oracle", "Nave espacial guardada exitosamente");
        } catch (Exception e) {
            result.put("oracle", "Error al guardar en Oracle: " + e.getMessage());
        }

        try {
            // Guardar en MySQL (si está configurado)
            mysqlRepository.saveUsuario(usuarioNombre, usuarioEmail);
            result.put("mysql", "Usuario guardado exitosamente");
        } catch (Exception e) {
            result.put("mysql", "Error al guardar en MySQL: " + e.getMessage());
        }

        return result;
    }

    /**
     * Verifica el estado de todas las bases de datos
     */
    public Map<String, Object> checkDatabaseHealth() {
        Map<String, Object> health = new HashMap<>();
        
        // Verificar Oracle
        try {
            int totalNaves = oracleRepository.getTotalNaves();
            health.put("oracle", Map.of(
                "status", "UP",
                "total_records", totalNaves,
                "database_type", "Oracle"
            ));
        } catch (Exception e) {
            health.put("oracle", Map.of(
                "status", "DOWN",
                "error", e.getMessage(),
                "database_type", "Oracle"
            ));
        }

        // Verificar MySQL
        try {
            int totalUsuarios = mysqlRepository.getTotalUsuarios();
            health.put("mysql", Map.of(
                "status", "UP",
                "total_records", totalUsuarios,
                "database_type", "MySQL"
            ));
        } catch (Exception e) {
            health.put("mysql", Map.of(
                "status", "DOWN",
                "error", e.getMessage(),
                "database_type", "MySQL"
            ));
        }

        return health;
    }
} 