import historico
def menu():
    while True:
        print("===== HISTORICO DE PARTIDAS =====")
        print("1 - Listar partidas")
        print("2 - Alterar jogador")
        print("3 - Excluir partida")
        print("0 - Sair")
        opcao = input("Escolha uma opcÃo: ")
        if opcao == "1":
            historico.listar_partidas()
        elif opcao == "2":
            id_partida = input("Digite o ID: ")
            nome = input("Digite o novo nome: ").strip()
            if nome != "":
                historico.alterar_partida(id_partida, nome)
            else:
                print("Nome inválido.")
        elif opcao == "3":
            id_partida = input("Digite o ID: ")
            historico.excluir_partida(id_partida)
        elif opcao == "0":
            break
        else:
            print("Opcao inválida.")
menu()