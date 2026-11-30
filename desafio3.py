# -*- coding: utf-8 -*
# desafio3.py — Desafio 3: fazer um arquivo separado onde:
    # 1. Desafio 1: Copie o Passo 4 e expanda SIBIU à mão.
        # A fronteira ordenada deve ser: 
        # RIMNICU VILCEA (413), FAGARAS (415), TIMISOARA (447),
            # ZERIND (449), ARAD (646) e ORADEA(671)
        # Por que ARAD apareceu?
    # 2. Desafio 2: Ordene por no[1] (o G) em vez de no[0].
        # Que nó sai primeiro? Esse critério é a busca de custo uniforme.

from mapa import mapa_romenia, heuristica_bucareste

inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]
print('Fronteira no começo:', fronteira)


#------------------------DESAFIO 1------------------------#
# Arad apareceu porque iniciamos em Arad, e continuamos de Arad
    # a caminho de Bucareste. Como o caminho é uma "mão dupla"
    # serve tanto pra ir quanto voltar, por isso aparece 2x
    # ele nao esta desconsiderando por onde já passou e sim
    # listando tudo

no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

print()
print('Fronteira depois de expandir Arad (ordem de inserção):')
for item in fronteira:
    print(' ', item)

fronteira.sort(key=lambda no: no[0])
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print(' ', item)


no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))
print()
print('Fronteira depois de expandir Sibiu (ordem de inserção):')
for item in fronteira:
    print(' ', item)

fronteira.sort(key=lambda no: no[0])
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print(' ', item)


#------------------------DESAFIO 2------------------------#
# O primeiro nó a sair é Zerind

fronteira.sort(key=lambda no: no[1])
print()
print('Fronteira ordenada pelo g (posição 1 da tupla):')
for item in fronteira:
    print(' ', item)

proximo = fronteira.pop(0)
print()
print('Próximo NÓ a expandir:', proximo[2], 'com g =', proximo[1])

