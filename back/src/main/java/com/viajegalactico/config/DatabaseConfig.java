package com.viajegalactico.config;

import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.jdbc.DataSourceBuilder;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Primary;
import org.springframework.orm.jpa.JpaTransactionManager;
import org.springframework.orm.jpa.LocalContainerEntityManagerFactoryBean;
import org.springframework.orm.jpa.vendor.HibernateJpaVendorAdapter;
import org.springframework.transaction.PlatformTransactionManager;

import javax.sql.DataSource;
import java.util.HashMap;
import java.util.Map;

@Configuration
public class DatabaseConfig {

    // Configuración para Oracle (Base de datos principal)
    @Primary
    @Bean(name = "oracleDataSource")
    @ConfigurationProperties(prefix = "spring.datasource.oracle")
    public DataSource oracleDataSource() {
        return DataSourceBuilder.create().build();
    }

    // Configuración para Oracle Esquema 2 (Base de datos secundaria)
    @Bean(name = "oracleSchema2DataSource")
    @ConfigurationProperties(prefix = "spring.datasource.oracle-schema2")
    public DataSource oracleSchema2DataSource() {
        return DataSourceBuilder.create().build();
    }

    // Configuración para Oracle Esquema 3 (Base de datos terciaria)
    @Bean(name = "oracleSchema3DataSource")
    @ConfigurationProperties(prefix = "spring.datasource.oracle-schema3")
    public DataSource oracleSchema3DataSource() {
        return DataSourceBuilder.create().build();
    }

    // EntityManager para Oracle
    @Primary
    @Bean(name = "oracleEntityManager")
    public LocalContainerEntityManagerFactoryBean oracleEntityManager(
            @Qualifier("oracleDataSource") DataSource dataSource) {
        
        LocalContainerEntityManagerFactoryBean em = new LocalContainerEntityManagerFactoryBean();
        em.setDataSource(dataSource);
        em.setPackagesToScan("com.viajegalactico.model.oracle");
        em.setPersistenceUnitName("oraclePU");

        HibernateJpaVendorAdapter vendorAdapter = new HibernateJpaVendorAdapter();
        vendorAdapter.setDatabasePlatform("org.hibernate.dialect.Oracle12cDialect");
        em.setJpaVendorAdapter(vendorAdapter);

        Map<String, Object> properties = new HashMap<>();
        properties.put("hibernate.hbm2ddl.auto", "update");
        properties.put("hibernate.show_sql", "true");
        properties.put("hibernate.format_sql", "true");
        em.setJpaPropertyMap(properties);

        return em;
    }

    // EntityManager para Oracle Esquema 2
    @Bean(name = "oracleSchema2EntityManager")
    public LocalContainerEntityManagerFactoryBean oracleSchema2EntityManager(
            @Qualifier("oracleSchema2DataSource") DataSource dataSource) {
        
        LocalContainerEntityManagerFactoryBean em = new LocalContainerEntityManagerFactoryBean();
        em.setDataSource(dataSource);
        em.setPackagesToScan("com.viajegalactico.model.oracle.schema2");
        em.setPersistenceUnitName("oracleSchema2PU");

        HibernateJpaVendorAdapter vendorAdapter = new HibernateJpaVendorAdapter();
        vendorAdapter.setDatabasePlatform("org.hibernate.dialect.Oracle12cDialect");
        em.setJpaVendorAdapter(vendorAdapter);

        Map<String, Object> properties = new HashMap<>();
        properties.put("hibernate.hbm2ddl.auto", "update");
        properties.put("hibernate.show_sql", "true");
        properties.put("hibernate.format_sql", "true");
        em.setJpaPropertyMap(properties);

        return em;
    }

    // EntityManager para Oracle Esquema 3
    @Bean(name = "oracleSchema3EntityManager")
    public LocalContainerEntityManagerFactoryBean oracleSchema3EntityManager(
            @Qualifier("oracleSchema3DataSource") DataSource dataSource) {
        
        LocalContainerEntityManagerFactoryBean em = new LocalContainerEntityManagerFactoryBean();
        em.setDataSource(dataSource);
        em.setPackagesToScan("com.viajegalactico.model.oracle.schema3");
        em.setPersistenceUnitName("oracleSchema3PU");

        HibernateJpaVendorAdapter vendorAdapter = new HibernateJpaVendorAdapter();
        vendorAdapter.setDatabasePlatform("org.hibernate.dialect.Oracle12cDialect");
        em.setJpaVendorAdapter(vendorAdapter);

        Map<String, Object> properties = new HashMap<>();
        properties.put("hibernate.hbm2ddl.auto", "update");
        properties.put("hibernate.show_sql", "true");
        properties.put("hibernate.format_sql", "true");
        em.setJpaPropertyMap(properties);

        return em;
    }

    // TransactionManager para Oracle
    @Primary
    @Bean(name = "oracleTransactionManager")
    public PlatformTransactionManager oracleTransactionManager(
            @Qualifier("oracleEntityManager") LocalContainerEntityManagerFactoryBean entityManager) {
        
        JpaTransactionManager transactionManager = new JpaTransactionManager();
        transactionManager.setEntityManagerFactory(entityManager.getObject());
        return transactionManager;
    }

    // TransactionManager para Oracle Esquema 2
    @Bean(name = "oracleSchema2TransactionManager")
    public PlatformTransactionManager oracleSchema2TransactionManager(
            @Qualifier("oracleSchema2EntityManager") LocalContainerEntityManagerFactoryBean entityManager) {
        
        JpaTransactionManager transactionManager = new JpaTransactionManager();
        transactionManager.setEntityManagerFactory(entityManager.getObject());
        return transactionManager;
    }

    // TransactionManager para Oracle Esquema 3
    @Bean(name = "oracleSchema3TransactionManager")
    public PlatformTransactionManager oracleSchema3TransactionManager(
            @Qualifier("oracleSchema3EntityManager") LocalContainerEntityManagerFactoryBean entityManager) {
        
        JpaTransactionManager transactionManager = new JpaTransactionManager();
        transactionManager.setEntityManagerFactory(entityManager.getObject());
        return transactionManager;
    }
} 