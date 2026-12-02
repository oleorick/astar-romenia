# -*- coding: utf-8 -*-
# a_estrela.py — Fase 6: o programa completo da busca A*.
# Rode com: python a_estrela.py
#
# f(n) = g(n) + h(n)
# g(n): km já percorridos desde a origem até n (custo real)
# h(n): km em linha reta de n até Bucareste (estimativa, heurística)
# f(n): estimativa do custo total do caminho que passa por n

# ----- PASSO 1: importar os dados -----
from mapa import mapa_romenia, heuristica_bucareste


# ----- PASSO 2: funções de apoio para imprimir -----
# Mesma ideia da mostrar_fronteira da Fase 4, mas em vez de dar print direto,
# ela devolve o texto pronto (return) para quem chamou decidir onde imprimir.
def resumo_fronteira(fronteira):
    """Texto curto com a fronteira: Cidade(f) separados por vírgula."""
    # Expressão geradora dentro do join: é um jeito compacto de fazer aquele
    # loop com partes = [] e partes.append(...) da Fase 4 em uma linha só.
    # O for desempacota cada nó da fronteira e monta 'Cidade(f)', depois o join
    # cola tudo separando por vírgula e espaço.
    return ', '.join(f'{cidade}({f})' for f, g, cidade, caminho in fronteira)


# ----- PASSO 3: a busca A*, recebendo o grafo e a heurística -----
# Agora a FUNÇÃO recebe GRAFO e HEURISTICA como PARÂMETROS.
# Assim o algoritmo não fica preso à Romênia e serve para qualquer mapa (tipo um GPS).
# Mostrar=True é um PARÂMETRO COM VALOR PADRÃO (opcional).
# Se quem chamar não passar nada, ele assume True e imprime o passo a passo.
# Se passar mostrar=False, ele roda em silêncio e só devolve o resultado.
def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    """Busca A* em grafo. Devolve (caminho, custo) ou (None, infinito).

    Cada nó da fronteira é a tupla (f, g, cidade, caminho); o f fica na
    posição 0 porque é por ele que a fronteira é ordenada.
    """
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0  # contador para numerar cada passo na tela (1, 2, 3...)

    if mostrar:
        print(f'--- Busca A* de {inicio} para {objetivo} ---')

    # Enquanto houver nós na fila de espera (lista vazia [] vale como False)
    while fronteira:
        iteracao = iteracao + 1
        # Ordena a fronteira pelo menor f (posição [0] da tupla) e tira o primeiro
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if mostrar:
            # Em Python, strings lado a lado dentro de parênteses são coladas
            # numa frase só — serve para quebrar linhas longas sem quebrar o print.
            print(f'{iteracao}. Expandindo: {cidade_atual} | '
                  f'g(n)={g_atual}, h(n)={heuristica[cidade_atual]} '
                  f'-> f(n)={f_atual}')

        # Teste de objetivo ao RETIRAR o nó da fronteira (garante o menor caminho
        # de 418 km via Pitesti e não cai na armadilha dos 450 km via Fagaras).
        # O return funciona como freio de mão absoluto: encerra o while e a função.
        if cidade_atual == objetivo:
            return caminho, g_atual

        # Se a cidade já foi expandida por um caminho melhor, pula pra próxima volta
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        # Grafo.get(cidade_atual, []) funciona igual grafo[cidade_atual],
        # mas se a cidade não existir no DICIONÁRIO, devolve uma LISTA vazia []
        # em vez de travar o programa com KeyError.
        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

        # Se mostrar for True, ordena a fronteira só para imprimir bonito na tela
        if mostrar:
            fronteira.sort(key=lambda no: no[0])
            print('   fronteira:', resumo_fronteira(fronteira))

    # Só chega aqui se a fronteira esvaziar sem achar o objetivo (falha)
    return None, float('inf')


# ----- PASSO 4: o programa principal -----
# Em vez de deixar prints e chamadas soltas pelo arquivo, organizamos tudo
# dentro da FUNÇÃO main() — é o ponto de entrada principal do programa.
def main():
    # Como não passamos 'mostrar', ele usa o padrão (True) e exibe o rastro completo
    caminho, custo = busca_a_estrela('Arad', 'Bucharest',
                                     mapa_romenia, heuristica_bucareste)
    print()
    print('--- Resultado ---')
    if caminho:
        print('Caminho encontrado:', ' -> '.join(caminho))
        print(f'Custo real total: {custo} km em {len(caminho) - 1} passos')
    else:
        print('Não foi possível encontrar um caminho.')

    # Teste de regressão: conferência automática contra o resultado do livro.
    # O 'and' exige que as duas condições sejam verdadeiras ao mesmo tempo.
    # Se alguém mexer no código no futuro e quebrar o algoritmo, o else avisa.
    if custo == 418 and len(caminho) - 1 == 4:
        print('Conferido: igual ao livro (418 km, 4 passos).')
    else:
        print('ATENÇÃO: o livro espera 418 km em 4 passos. Revise o código.')

    print()
    print('--- Outras origens (sem rastro) ---')
    # Testa a mesma função partindo de outras 4 cidades, agora com mostrar=False
    # para não poluir a tela com o passo a passo de cada uma.
    for origem in ['Timisoara', 'Oradea', 'Craiova', 'Iasi']:
        caminho, custo = busca_a_estrela(origem, 'Bucharest', mapa_romenia,
                                         heuristica_bucareste, mostrar=False)
        # :<10 alinha o nome à esquerda em 10 espaços; :>4 alinha o custo à direita em 4
        print(f'{origem:<10} {custo:>4} km  ', ' -> '.join(caminho))


# ----- PASSO 5: só roda o main() quando o arquivo é executado direto -----
# Atenção aos DOIS underlines de cada lado (__name__ e '__main__').
# Quando rodamos "python a_estrela.py" no terminal, o Python define __name__ como
# '__main__' e chama o main(). Mas se outro arquivo fizer "from a_estrela import ...",
# o __name__ vira 'a_estrela' e o main() NÃO roda sozinho nem imprime nada na tela.
if __name__ == '__main__':
    main()