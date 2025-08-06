package com.viajegalactico.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping("/api")
public class TestController {
    
    @GetMapping("/test")
    public Map<String, Object> test() {
        Map<String, Object> response = new HashMap<>();
        response.put("mensaje", "¡Backend Viaje Galactico funcionando!");
        response.put("timestamp", LocalDateTime.now());
        response.put("estado", "OK");
        response.put("puerto", "8080");
        return response;
    }
    
    @GetMapping("/health")
    public Map<String, Object> health() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("database", "Oracle");
        response.put("timestamp", LocalDateTime.now());
        return response;
    }
} 