# -*- coding: utf-8 -*-
# fase5_busca.py — Fase 5: o laço while que repete a expansão até chegar.
# Rode com: python fase5_busca.py

#def busca_a_estrela(inicio, objetivo): Transformamos todo o processo em
    # uma função reutilizável. Você diz de onde sai e para onde vai, e ela faz o resto.
# while fronteira - Em Python, uma lista vazia ([]) é considerada falsa,
    # e uma lista com itens é verdadeira. Esse comando significa:
    # continue repetindo este bloco enquanto a fronteira não estiver vazia.
# if cidade_atual == objetivo - O nosso teste de objetivo, estrategicamente
    # colocado logo após o pop(0) e o desempacotamento.
# return caminho, g_atual - Devolve dois valores de uma vez:
    # a rota completa e o custo total.
#
# while fronteira - Em Python, uma lista vazia [] é avaliada como False.
    # Enquanto houver cidades na fila de espera, o laço roda.
    # Se a fronteira esvaziar completamente e ele não achar o destino,
    # o programa sai do laço e devolve None (falha).
# if cidade_atual == objetivo - É o nosso teste de objetivo.
    # Ele acontece logo depois que a cidade sai da fronteira (pop(0)),
    # garantindo que a gente pegue o caminho mais barato
    # (418 km via Pitesti) e não caia na armadilha do
    # primeiro que aparece (450 km via Fagaras).
# return caminho, g_atual - Quando achamos Bucareste, esse comando
    # funciona como um freio de mão absoluto: ele cancela o laço while,
    # aborta a função inteira na hora e devolve o trajeto completo junto
    # com o custo total para quem chamou.
#
# ----- PASSO 1: importar os dados -----
from mapa import mapa_romenia, heuristica_bucareste

# ----- PASSO 2: a função de busca A* -----
def busca_a_estrela(inicio, objetivo):
    """Devolve (caminho, custo) do melhor caminho, ou (None, infinito)."""
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        # escolhe o nó de menor f
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # teste de objetivo: feito ao RETIRAR o nó, não ao gerar
        if cidade_atual == objetivo:
            return caminho, g_atual

        # cidade já explorada por um caminho melhor: descarta
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        # gera os filhos e coloca na fronteira
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf')

# ----- PASSO 3: chamar a função e mostrar o resultado -----
caminho, custo = busca_a_estrela('Arad', 'Bucharest')
print('Caminho:', ' -> '.join(caminho))
print('Custo :', custo, 'km')
print('Passos :', len(caminho) - 1, 'estradas')