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