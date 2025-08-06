package com.viajegalactico.repository;

import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

import javax.persistence.EntityManager;
import javax.persistence.PersistenceContext;
import javax.persistence.Query;
import java.util.List;
import java.util.Map;

@Repository
@Transactional("mysqlTransactionManager")
public class MySQLRepository {

    @PersistenceContext(unitName = "mysqlPU")
    private EntityManager entityManager;

    public List<Map<String, Object>> getUsuarios() {
        Query query = entityManager.createNativeQuery(
            "SELECT * FROM usuarios WHERE activo = 1"
        );
        return query.getResultList();
    }

    public void saveUsuario(String nombre, String email) {
        Query query = entityManager.createNativeQuery(
            "INSERT INTO usuarios (nombre, email, activo) VALUES (?, ?, 1)"
        );
        query.setParameter(1, nombre);
        query.setParameter(2, email);
        query.executeUpdate();
    }

    public int getTotalUsuarios() {
        Query query = entityManager.createNativeQuery(
            "SELECT COUNT(*) FROM usuarios WHERE activo = 1"
        );
        return ((Number) query.getSingleResult()).intValue();
    }
} 