# main.py
# Menu principal e controle da execução do SmartPark.
# Na Fase 02, os contadores e o faturamento ficam salvos no MySQL:
# o main busca os valores atuais no banco sempre que precisa deles.

import mysql.connector
import config                                                # import
from movimentacao import registrar_entrada, registrar_saida  # from ... import
import movimentacao as mov                                   # import ... as (apelido)
import relatorios as rel                                     # import ... as (apelido)


def exibir_menu():
    """Mostra as opções do menu principal."""
    print("\n" + config.LINHA)
    print(f"        {config.NOME_SISTEMA} - SISTEMA")
    print(config.LINHA)
    print("1 - Registrar entrada de veículo")
    print("2 - Registrar saída de veículo")
    print("3 - Consultar vagas disponíveis")
    print("4 - Consultar faturamento")
    print("5 - Relatório de movimentações")
    print("6 - Consultar tabela de preços")
    print("7 - Listar veículos estacionados")
    print("0 - Encerrar sistema")
    print(config.LINHA)


def ler_opcao():
    """Lê a opção do menu. Repete até o usuário digitar um número inteiro."""
    while True:
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("[ERRO] Digite apenas o número da opção.")
        else:
            return opcao


def main():
    # Testa o banco antes de abrir o menu: conexão e tabelas
    try:
        mov.contar_veiculos()
    except mysql.connector.Error:
        print("[ERRO] Não foi possível acessar o banco. Verifique se o MySQL está ligado")
        print("e se o script banco.sql foi executado.")
        return

    executando = True

    while executando:
        exibir_menu()
        opcao = ler_opcao()

        match opcao:
            case 1:
                registrar_entrada()

            case 2:
                resultado = registrar_saida()
                # None significa saída recusada: nada foi alterado
                if resultado is not None:
                    placa, modelo, cor, horas, valor = resultado
                    rel.exibir_comprovante(placa, modelo, cor, horas, valor, mov.contar_veiculos())

            case 3:
                rel.exibir_vagas(mov.contar_veiculos())

            case 4:
                entradas, saidas, faturamento = mov.buscar_resumo()
                rel.exibir_faturamento(faturamento, saidas)

            case 5:
                entradas, saidas, faturamento = mov.buscar_resumo()
                rel.exibir_relatorio(entradas, saidas, mov.contar_veiculos(), faturamento)

            case 6:
                rel.exibir_tabela_precos()

            case 7:
                rel.exibir_veiculos(mov.listar_veiculos())

            case 0:
                entradas, saidas, faturamento = mov.buscar_resumo()
                rel.exibir_resumo_final(entradas, saidas, faturamento)
                print("\nObrigado por utilizar o SmartPark. Até logo!")
                executando = False

            case _:
                print("\n[ERRO] Opção inválida! Escolha uma opção do menu.")


main()