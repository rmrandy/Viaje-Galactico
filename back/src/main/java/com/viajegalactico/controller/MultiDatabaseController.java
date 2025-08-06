package com.viajegalactico.controller;

import com.viajegalactico.service.MultiDatabaseService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/multi-db")
public class MultiDatabaseController {

    @Autowired
    private MultiDatabaseService multiDatabaseService;

    /**
     * Obtiene datos de todas las bases de datos configuradas
     */
    @GetMapping("/data")
    public Map<String, Object> getAllData() {
        return multiDatabaseService.getDataFromAllDatabases();
    }

    /**
     * Guarda datos en múltiples bases de datos
     */
    @PostMapping("/save")
    public Map<String, String> saveData(@RequestBody Map<String, String> request) {
        String naveNombre = request.get("naveNombre");
        String naveModelo = request.get("naveModelo");
        String usuarioNombre = request.get("usuarioNombre");
        String usuarioEmail = request.get("usuarioEmail");

        return multiDatabaseService.saveDataToAllDatabases(
            naveNombre, naveModelo, usuarioNombre, usuarioEmail
        );
    }

    /**
     * Verifica el estado de todas las bases de datos
     */
    @GetMapping("/health")
    public Map<String, Object> checkHealth() {
        return multiDatabaseService.checkDatabaseHealth();
    }

    /**
     * Obtiene información de configuración de bases de datos
     */
    @GetMapping("/config")
    public Map<String, Object> getDatabaseConfig() {
        return Map.of(
            "databases", Map.of(
                "oracle", Map.of(
                    "type", "Oracle",
                    "url", "jdbc:oracle:thin:@34.72.15.145:1521:XE",
                    "status", "configured"
                ),
                "mysql", Map.of(
                    "type", "MySQL",
                    "url", "jdbc:mysql://localhost:3306/viaje_galactico_mysql",
                    "status", "optional"
                ),
                "postgres", Map.of(
                    "type", "PostgreSQL",
                    "url", "jdbc:postgresql://localhost:5432/viaje_galactico_postgres",
                    "status", "optional"
                )
            ),
            "total_databases", 3,
            "primary_database", "Oracle"
        );
    }
} 