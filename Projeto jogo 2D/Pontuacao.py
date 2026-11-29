import os

arquivoscores = "scores.txt"


def carregarhistorico():
    if not os.path.exists(arquivoscores):
        return []

    arq = open(arquivoscores, "r", encoding="utf-8")
    linhas = []
    for linha in arq:
        if linha.strip() != "":
            linhas.append(linha.strip())
    arq.close()
    return linhas


def salvarscore(pontos, status):
    historico = carregarhistorico()
    rodada = len(historico) + 1

    arq = open(arquivoscores, "a", encoding="utf-8")
    arq.write(f"Rodada {rodada}: {pontos} pts ({status})\n")
    arq.close()
