package com.viajegalactico;

import org.hibernate.Session;
import org.hibernate.SessionFactory;

public class TestConexion {
    
    public static void main(String[] args) {
        System.out.println("Probando conexión a la base de datos...");
        
        try {
            // Obtiene la sesión de Hibernate
            SessionFactory sessionFactory = HibernateUtil.getSessionFactory();
            Session session = sessionFactory.openSession();
            
            System.out.println("¡Conexión exitosa! 🔥🚀🔥🚀🔥🚀");
            System.out.println("SessionFactory creado: " + sessionFactory);
            System.out.println("Sesión abierta: " + session);
            
            // Cierra la sesión
            session.close();
            
        } catch (Exception e) {
            System.err.println("Error al conectar con la base de datos: " + e.getMessage());
            e.printStackTrace();
        } finally {
            // Cierra la SessionFactory
            HibernateUtil.shutdown();
        }
    }
} 