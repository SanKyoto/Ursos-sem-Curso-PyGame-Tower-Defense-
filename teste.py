import historico
historico.arquivo = "historico_teste.csv"
with open(historico.arquivo, "w") as f:
    f.write("")
for i in range(50):
    historico.salvar_partida(f"Jogador {i + 1}", 10, 15, 500, "vitoria", False)
partidas = historico.ler_partidas()
print(f"Total de registros: {len(partidas)}")
historico.alterar_partida(1, "Jogador Alterado")
historico.excluir_partida(2)
partidas = historico.ler_partidas()
print(partidas[0])
print(f"Total de registros: {len(partidas)}")