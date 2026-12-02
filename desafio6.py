# -*- coding: utf-8 -*-
# desafio6.py — Desafios da Fase 6:
# 1. Trocar a heurística por zero (Busca de Custo Uniforme) e comparar iterações.
# 2. Rodar a busca a partir de Lugoj, Mehadia e Eforie.
# 3. Contar quantas vezes o laço while roda e imprimir no resultado.
# Rode com: python desafio6.py

# ----- PASSO 1: importar os dados e a função pronta -----
# Trazemos os dicionários do arquivo mapa.py e a FUNÇÃO busca_a_estrela
# do arquivo a_estrela.py.
# Detalhe importante: como colocamos "if __name__ == '__main__':" lá no
# a_estrela.py, a gente consegue importar a FUNÇÃO aqui sem o main() dela
# sair rodando sozinho na tela.
from mapa import mapa_romenia, heuristica_bucareste
from a_estrela import busca_a_estrela


# ----- DESAFIO 1: heurística zerada (Busca de Custo Uniforme) -----
print('=== DESAFIO 1: Heurística zerada (h = 0) ===')

# Aqui criamos um DICIONÁRIO novo chamado H_ZERO em uma linha só
# (o Python chama isso de dict comprehension).
# O FOR percorre cada cidade (c) de MAPA_ROMENIA e coloca o valor 0 pra ela.
# Como h(n) virou 0 pra todo mundo, a conta f(n) = g(n) + 0 vira só g(n).
# Ou seja: sem a bússola da heurística, o A* vira Busca de Custo Uniforme.
h_zero = {c: 0 for c in mapa_romenia}

# Chamamos a FUNÇÃO passando H_ZERO no lugar de HEURISTICA_BUCARESTE.
# Como não passamos mostrar=False, ele usa o padrão (True) e mostra o rastro.
# O resultado continua sendo o melhor caminho (418 km), mas o algoritmo
# trabalha muito mais: sobe de 6 para 14 iterações porque vai "no escuro".
caminho, custo = busca_a_estrela('Arad', 'Bucharest', mapa_romenia, h_zero)
print('Caminho:', ' -> '.join(caminho))
print(f'Custo  : {custo} km em {len(caminho) - 1} passos')


# ----- DESAFIO 2: rodar a partir de Lugoj, Mehadia e Eforie -----
print()
print('=== DESAFIO 2: Origens Lugoj, Mehadia e Eforie ===')

# Aqui criamos um FOR para testar 3 cidades novas de saída até Bucareste.
# Passamos mostrar=False para a FUNÇÃO rodar em silêncio e devolver só
# a TUPLA (caminho, custo), sem imprimir o rastro gigante de cada uma.
for origem in ['Lugoj', 'Mehadia', 'Eforie']:
    caminho, custo = busca_a_estrela(origem, 'Bucharest', mapa_romenia,
                                     heuristica_bucareste, mostrar=False)
    # f-string alinhada: :<10 reserva 10 espaços à esquerda pro nome da cidade
    # e :>4 reserva 4 espaços à direita pro custo em km.
    print(f'{origem:<10} {custo:>4} km  ', ' -> '.join(caminho))


# ----- DESAFIO 3: contar quantas vezes o laço while roda -----
# A busca_a_estrela original só devolve 2 coisas: (caminho, custo).
# Aqui criamos uma versão adaptada (BUSCA_COM_CONTAGEM) que devolve
# 3 coisas no RETURN: (caminho, custo, iteracoes).
def busca_com_contagem(inicio, objetivo, grafo, heuristica):
    """Igual ao busca_a_estrela, mas devolve também o número de iterações do while."""
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracoes = 0  # variável contadora: começa em 0 e soma +1 a cada volta do WHILE

    while fronteira:
        # Cada vez que o WHILE começa uma volta nova, aumenta o contador em 1
        iteracoes = iteracoes + 1

        # Ordena a FRONTEIRA pelo menor f (posição [0] da TUPLA) e tira o primeiro
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Teste de objetivo ao retirar o nó: freio de mão absoluto.
        # Encerra o WHILE e devolve o caminho, o custo real (g) e quantas voltas deu.
        if cidade_atual == objetivo:
            return caminho, g_atual, iteracoes

        # Se a cidade já foi atendida antes, pula pra próxima volta do WHILE
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        # Gera os vizinhos usando .get() para não quebrar se a cidade não existir
        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    # Plano B: se a FRONTEIRA esvaziar sem achar o objetivo, devolve falha + voltas
    return None, float('inf'), iteracoes


print()
print('=== DESAFIO 3: Comparando iterações (A* vs Custo Uniforme) ===')

# Como a FUNÇÃO agora devolve 3 valores, desempacotamos os 3 de uma vez:
# primeiro com a heurística real (A*) e depois com h_zero (Custo Uniforme).
cam_astar, custo_astar, it_astar = busca_com_contagem(
    'Arad', 'Bucharest', mapa_romenia, heuristica_bucareste
)
cam_ucs, custo_ucs, it_ucs = busca_com_contagem(
    'Arad', 'Bucharest', mapa_romenia, h_zero
)

# Exibe lado a lado a prova final: os dois acham 418 km, mas o A* economiza
# mais da metade do trabalho (6 iterações contra 14).
print(f'A* (com heurística) : {custo_astar} km em {it_astar} iterações ->', ' -> '.join(cam_astar))
print(f'Custo Uniforme (h=0): {custo_ucs} km em {it_ucs} iterações ->', ' -> '.join(cam_ucs))