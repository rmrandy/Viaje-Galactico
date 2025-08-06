package com.viajegalactico;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.domain.EntityScan;
import org.springframework.data.jpa.repository.config.EnableJpaRepositories;

@SpringBootApplication
@EntityScan("com.viajegalactico.model")
@EnableJpaRepositories("com.viajegalactico.repository")
public class ViajeGalacticoApplication {
    
    public static void main(String[] args) {
        SpringApplication.run(ViajeGalacticoApplication.class, args);
        System.out.println("🚀 Servidor Viaje Galactico iniciado!");
        System.out.println("📡 Puerto: 8080");
        System.out.println("🌐 URL: http://localhost:8080");
    }
} 