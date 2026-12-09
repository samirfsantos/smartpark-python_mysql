# SmartPark — Sistema de Controle de Estacionamento

Projeto da Fase 02 da disciplina **Programação Estruturada em Python** </BR>
INTEGRANDO COM O MYSQL</BR>
~~Projeto da Fase 01 da disciplina **Programação Estruturada em Python**.~~

O SmartPark é um sistema de terminal que controla a entrada e a saída de veículos 
de um estacionamento, acompanha a ocupação das vagas, calcula as cobranças e 
apresenta o faturamento e um relatório das movimentações.


## Integrantes

Samir Freitas dos Santos - samirsantos@gmail.com</br>
Gabriel Henrique Santos Araújo - gabriel.santos.araujo@maisunifacisa.com.br


## Funcionalidades

## Menu
1. **Registrar entrada** — verifica se há vaga, pede placa, modelo e cor, grava o veículo no banco e informa as vagas restantes..
2. **Registrar saída** — pede a placa e as horas de permanência, calcula o valor, remove o veículo do banco e emite um comprovante
3. **Consultar vagas** — mostra capacidade, vagas ocupadas, vagas livres e taxa de ocupação.
4. **Consultar faturamento** — mostra o total arrecadado, as saídas e a média por saída.
5. **Relatório de movimentações** — resumo de entradas, saídas, ocupação e faturamento.
6. **Tabela de preços** — tarifa por hora e simulação de 1 a 5 horas.
7. **Listar todos os carros** - mostra todos os carros estacionados no momento
0. **Encerrar** — exibe o resumo final e fecha o programa.


## Validações importantes

- Texto digitado no lugar de número é tratado com try/except e o usuário pode tentar de novo.
- Entrada com estacionamento lotado e saída com estacionamento vazio são recusadas.
- Permanência igual a zero ou negativa é rejeitada.
- Opção inexistente no menu exibe mensagem e volta ao menu.
- A média de faturamento não divide por zero quando não há saídas.
- A placa deve ter 7 caracteres
- Não é possível dar entrada em uma placa já estacionada, nem saída em uma placa que não esta
- Se o MySQL estiver desligado, o sistema avisa e encerra sem erro


## Estrutura do projeto

SmartPark/<br>
├── main.py          # Menu principal e local onde vai ter da execução do projeto em si<br>
├── movimentacao.py  # Regras de entrada e saída de veículos<br>
├── financeiro.py    # Cálculos de cobrança e faturamento<br>
├── relatorios.py    # Exibição de relatórios operacionais<br>
├── config.py        # Constantes e configurações<br>
├── README.md        # Apresentação e instruções do projeto<br>
└── .gitignore       # Arquivos ignorados pelo Git<br>

## CRUD

| Operação | Onde acontece |
|---|---|
| INSERT | entrada de veículo |
| DELETE | saída de veículo |
| UPDATE | total de entradas, saídas e faturamento (tabela `resumo`) |
| SELECT | consultas, relatórios e verificação de placa |


## Requisitos

- Python 3.10 ou superior
- MySQL Server 8 ou superior.
- Biblioteca `mysql-connector-python`


## Como executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/samirfsantos/smartpark-python_mysql.git
   cd smartpark-python_mysql
   ```

2. Execute o script `banco.sql` no MySQL Workbench (o SQL também está na seção abaixo).
3. Ajuste usuário e senha do MySQL em `config.py`, pois o meu deve ser diferente do seu
4. Instale a biblioteca: `py -m pip show mysql-connector-python` (ou pelas configuracoes do PyCharm).
5. Execute o sistema: `python main.py`

## SQL do Projeto
```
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
```