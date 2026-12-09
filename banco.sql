CREATE DATABASE IF NOT EXISTS db_smartpark
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE db_smartpark;

CREATE TABLE IF NOT EXISTS veiculos_estacionados (
    id INT AUTO_INCREMENT PRIMARY KEY,
    placa VARCHAR(7) NOT NULL UNIQUE,
    modelo VARCHAR(50) NOT NULL,
    cor VARCHAR(30) NOT NULL,
    data_entrada DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Uma única linha (id = 1) com os totais acumulados.
-- Atualizada a cada entrada e saída.
CREATE TABLE IF NOT EXISTS resumo (
    id INT PRIMARY KEY,
    total_entradas INT NOT NULL DEFAULT 0,
    total_saidas INT NOT NULL DEFAULT 0,
    faturamento DECIMAL(10,2) NOT NULL DEFAULT 0.00
);

-- inserir isso para já iniciar com o registro mestre
INSERT INTO resumo (id) VALUES (1);


-- isso vai zerar os dados do banco
-- TRUNCATE TABLE veiculos_estacionados;
-- UPDATE resumo SET total_entradas = 0, total_saidas = 0, faturamento = 0.00 WHERE id = 1;