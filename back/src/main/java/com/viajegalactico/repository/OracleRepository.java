package com.viajegalactico.repository;

import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

import javax.persistence.EntityManager;
import javax.persistence.PersistenceContext;
import javax.persistence.Query;
import java.util.List;
import java.util.Map;

@Repository
@Transactional("oracleTransactionManager")
public class OracleRepository {

    @PersistenceContext(unitName = "oraclePU")
    private EntityManager entityManager;

    public List<Map<String, Object>> getNavesEspaciales() {
        Query query = entityManager.createNativeQuery(
            "SELECT * FROM naves_espaciales WHERE estado = 'ACTIVA'"
        );
        return query.getResultList();
    }

    public void saveNaveEspacial(String nombre, String modelo) {
        Query query = entityManager.createNativeQuery(
            "INSERT INTO naves_espaciales (nombre, modelo, estado) VALUES (?, ?, 'ACTIVA')"
        );
        query.setParameter(1, nombre);
        query.setParameter(2, modelo);
        query.executeUpdate();
    }

    public int getTotalNaves() {
        Query query = entityManager.createNativeQuery(
            "SELECT COUNT(*) FROM naves_espaciales"
        );
        return ((Number) query.getSingleResult()).intValue();
    }
} 