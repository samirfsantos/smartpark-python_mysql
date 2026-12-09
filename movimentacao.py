# movimentacao.py
# Regras de entrada e saída de veículos.
# A ocupação atual é recebida do main por parâmetro (o config fornece apenas o valor inicial)
# e devolve o resultado da operação e quem vai atualizar/incrementar os contadores é o main tambem

# RF01 — Registrar entrada
# RF02 — Registrar saída

# movimentacao.py
# Regras de entrada e saída de veículos e acesso ao banco MySQL.

import mysql.connector
import config
from financeiro import calcular_valor


def conectar():
    """os dados de conexao estao no config"""
    return mysql.connector.connect(
        host=config.DB_HOST,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME
    )


def contar_veiculos():
    """quantos veículos estão estacionados."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT COUNT(*) FROM veiculos_estacionados")
    total = cursor.fetchone()[0]
    conexao.close()
    return total


def buscar_veiculo(placa):
    """retorna o modelo e a cor do veículo, ou None se não estiver estacionado."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT modelo, cor FROM veiculos_estacionados WHERE placa = %s", (placa,))
    veiculo = cursor.fetchone()
    conexao.close()
    return veiculo


def buscar_resumo():
    """Total de entradas, total de saídas e faturamento."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "SELECT total_entradas, total_saidas, faturamento FROM resumo WHERE id = 1"
    )
    linha = cursor.fetchone()
    conexao.close()

    entradas, saidas, faturamento = linha
    return entradas, saidas, float(faturamento)


# as regras continuam da mesma forma

def vagas_disponiveis(ocupadas):
    """Retorna quantas vagas ainda estão livres."""
    return config.CAPACIDADE_MAXIMA - ocupadas


def estacionamento_lotado(ocupadas):
    """Retorna True se não houver mais vagas."""
    return ocupadas >= config.CAPACIDADE_MAXIMA


def estacionamento_vazio(ocupadas):
    """Retorna True se não houver nenhum veículo estacionado."""
    return ocupadas <= 0



def ler_placa():
    """tem que ter 7 caracteres, poderiamos validar todos os padroes, mas nao sei como ainda"""
    while True:
        placa = input("Placa (sem hífen): ").strip().upper()
        if len(placa) != config.TAMANHO_PLACA:
            print("[ERRO] A placa deve ter 7 caracteres. Tente de novo.")
        else:
            return placa


def ler_horas_permanencia():
    """aqui tem que informar o tempo de permanencia"""
    while True:
        try:
            horas = int(input("Informe as horas de permanência: "))
        except ValueError:
            print("[ERRO] Digite apenas números inteiros. Tente novamente.")
        else:
            if horas <= 0:
                print("[ERRO] O tempo deve ser maior que zero. Tente novamente.")
            else:
                return horas
        finally:
            print("-" * 40)


def registrar_entrada():
    """testa a ocupacao, chama a funcao de ler a placa e informar
    o modelo e cor do veiculo, depois eh que ele insere na tabela de veiculos estacionados
    e atualiza o resumo do estacionamento"""

    ocupadas = contar_veiculos()
    if estacionamento_lotado(ocupadas):
        print("\n[ERRO] Estacionamento lotado! Entrada não permitida.")
        return

    placa = ler_placa()
    if buscar_veiculo(placa) is not None:
        print(f"\n[ERRO] O veículo {placa} já está estacionado.")
        return

    modelo = input("Modelo: ").strip()
    cor = input("Cor: ").strip()

    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute("INSERT INTO veiculos_estacionados (placa, modelo, cor) VALUES (%s, %s, %s)",
                       (placa, modelo, cor))
        cursor.execute("UPDATE resumo SET total_entradas = total_entradas + 1 WHERE id = 1")
        conexao.commit()
    except mysql.connector.Error:
        conexao.rollback()
        print("\n[ERRO] Falha ao gravar no banco. Entrada não registrada.")
    else:
        print("\n[OK] Entrada registrada com sucesso!")
        print(f"Vagas disponíveis: {vagas_disponiveis(ocupadas + 1)}")
    finally:
        conexao.close()


def registrar_saida():
    """ testa logo se o estacionamento está vazio
    pesquisa se tem o veiculo pela placa informada
    chama a funcao de calcular as horas e o valor
    Retorna (placa, modelo, cor, horas, valor) ou None se a saída foi recusada.
    """
    if estacionamento_vazio(contar_veiculos()):
        print("\n[ERRO] Não há veículos estacionados. Saída inválida.")
        return None

    placa = ler_placa()
    veiculo = buscar_veiculo(placa)
    if veiculo is None:
        print(f"\n[ERRO] O veículo {placa} não está estacionado.")
        return None

    horas = ler_horas_permanencia()
    valor = calcular_valor(horas)

    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute("DELETE FROM veiculos_estacionados WHERE placa = %s", (placa,))
        cursor.execute("UPDATE resumo SET total_saidas = total_saidas + 1, "
                       "faturamento = faturamento + %s WHERE id = 1", (valor,))
        conexao.commit()
    except mysql.connector.Error:
        conexao.rollback()
        print("\n[ERRO] Falha ao gravar no banco. Saída não registrada.")
        return None
    finally:
        conexao.close()

    modelo, cor = veiculo
    return placa, modelo, cor, horas, valor

def listar_veiculos():
    """exibe a placa, modelo, cor e data de entrada de todos os veículos estacionados."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT placa, modelo, cor, data_entrada FROM veiculos_estacionados "
                   "ORDER BY data_entrada")
    veiculos = cursor.fetchall()
    conexao.close()
    return veiculos