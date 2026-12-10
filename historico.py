import csv
arquivo = "historico.csv"
campos = ["id", "jogador", "onda", "vidas", "dinheiro", "resultado", "modo"]
def criar_arquivo():
    with open(arquivo, "a+", newline="", encoding="utf-8") as f:
        f.seek(0)
        if f.read() == "":
            escritor = csv.writer(f)
            escritor.writerow(campos)
def ler_partidas():
    criar_arquivo()
    with open(arquivo, "r", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        partidas = list(leitor)
    return partidas
def gerar_id():
    partidas = ler_partidas()
    maior_id = 0
    for i in partidas:
        if int(i["id"]) > maior_id:
            maior_id = int(i["id"])
    return maior_id + 1
def salvar_partida(nome, onda, vidas, dinheiro, resultado, modo):
    criar_arquivo()
    id_partida = gerar_id()
    if modo == True:
        modo = "Infinito"
    else:
        modo = "Normal"
    with open(arquivo, "a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow([id_partida, nome, onda, vidas, dinheiro, resultado, modo])
def listar_partidas():
    partidas = ler_partidas()
    for i in partidas:
        print(f"ID: {i['id']}")
        print(f"Jogador: {i['jogador']}")
        print(f"Onda: {i['onda']}")
        print(f"Vidas: {i['vidas']}")
        print(f"Dinheiro: {i['dinheiro']}")
        print(f"Resultado: {i['resultado']}")
        print(f"Modo: {i['modo']}")
        print("--------------------")
    print(f"Total de partidas: {len(partidas)}")
def atualizar_arquivo(partidas):
    with open(arquivo, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(partidas)
def alterar_partida(id_partida, novo_nome):
    partidas = ler_partidas()
    for i in partidas:
        if i["id"] == str(id_partida):
            i["jogador"] = novo_nome
            atualizar_arquivo(partidas)
            print("Registro alterado!")
            return
    print("Registro não encontrado.")
def excluir_partida(id_partida):
    partidas = ler_partidas()
    for i in partidas.copy():
        if i["id"] == str(id_partida):
            partidas.remove(i)
            atualizar_arquivo(partidas)
            print("Registro excluido!")
            return
    print("Registro não encontrado.")