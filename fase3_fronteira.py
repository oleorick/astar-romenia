# -*- coding: utf-8 -*-
# fase3_fronteira.py — Fase 3: o NÓ de busca e a fronteira, feitos à mão.
# Rode com: python fase3_fronteira.py

# ----- PASSO 1: importar os dados -----
from mapa import mapa_romenia, heuristica_bucareste

# ----- PASSO 2: montar o NÓ inicial e a fronteira -----
# Um NÓ é uma tupla com 4 posições: (f, g, cidade, caminho)
    # inicio = 'Arad' (la do mapa da romania)
    # G = 0 - custo do caminho até agora
    # H = 366 - a soma do km em linha reta ate BUCARESTE
        # na posição INICIO, que é ARAD
    #no_inicial = (G+H), G, INICIO, [inicio]
        # NÓ_INICIAL vai guardar a soma de G+H, o que esta
            # em H, o que esta em INICIO e criar uma LISTA
            # para adicionar as mudanças de INICIO
#
# O que entendi: criar 4 variáveis e declarar:
#   G = 0, H = 366 que tem na chave HEURISTICA_BURACESTE
#    na posição INICIO (que nesse caso é "Arad", que é onde
#    estamos iniciando) e a variável NO_INICIAL = uma TUPLA
#    com (a soma de G+H 0+366, G "que aqui é 0",  ARAD, e a
#    LISTA [ARAD - porque é onde estamos])
# Em seguiuda cria a váriavel FRONTEIRA recebendo o NÓ
#   inicial, no caso 0.
# E depois exibe na tela "Fronteira no começo: Arad"
#   porque é o que tem em no [0], que é o inicial
#
#
inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]
print('Fronteira no começo:', fronteira)



# ----- PASSO 3: tirar o primeiro NÓ da fronteira -----
#
# Aqui vamos criar a variavel NÓ e atribuir a ela
    # o que tiver na variavel FRONTEIRA e iniciar
    # junto um comando chamado POP que "tira" o
    # o que está dentro de fronteira inicio
# E cria as variaveis F_ATUAL, G_ATUAL,
    # CIDADE_ATUAL e CAMINHO e atribuir a elas
    # todos os dados que tem dentro de NÓ 0
# Depois exibe na tela qual o NÓ que retirou
    # e os dados respectivos dentro daquele NÓ
# Será exibido algo como:
    # NÓ retirado: (366, 0, 'Arad', ['Arad])
        #f = 366 | g = 0 | cidade = Arad, caminho = ['Arad']
    #Fronteira agora: []
# Onde ficari:
    # F (custo da distancia em linha reta bucareste) = 366 km
    # G (distancia percorrida atualmente) = 0 km
    # cidade = Arad (onde estou agora)
    # caminho = [Arad] (por onde andei)
#
no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
print()
print('NÓ retirado:', no)
print('  f =', f_atual, '| g =', g_atual, '| cidade =', cidade_atual,
      '| caminho =', caminho)
print('Fronteira agora:', fronteira)

# ----- PASSO 4: gerar os filhos (vizinhos) do NÓ retirado -----
# Aqui vamos criar um loop para expandir os vizinhos do NÓ que
    # foi retirado da posição (0)
# O FOR cria VIZINHO e CUSTO_ESTRADA e atribui para elas a 
    # TUPLA Zerind e 75, que esta dentro do arquivo MAPA_ROMENIA,
    # e usando a variavel CIDADE_ATUAL, do NÓ de cima (que tem o dado
    # ARAD) e começa a brincadeira, desempacotar os vizinhos de ARAD:
        #NOVO_G = cria NOVO_G, soma km atual com custo até destino e atribui o resultado
        #NOVO_H = cria NOVO_H usa o nome do vizinho e pega distancia em
            # linha reta daquele vizinho (km)
        #NOVO_F = cria NOVO_F e soma NOVO_G com NOVO_H
        #FRONTEIRA.APPEND (usa o comando APPEND na variavel FRONTEIRA do inicio do doc
            # e aplica a TUPLA (na lista dela, atribuindo NOVO_F, NOVO_G, VIZINHO,
            # NOVO_CAMINHO na ordem respectiva))
# Depois do LOOP do FOR rodar, vai exibir na tela os vizinhos expandidos que ele guardou
# E outro FOR vai somente exibir item por item que foi gerado pela FRONTEIRA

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


# ----- PASSO 5: ordenar a fronteira pelo f -----
# Aqui vamos organizar os vizinhos:
# Começa utilizando o comando SORT
    # que reorganiza do menor para o maior junto da KEY=LAMBDA
    # diz pro SORT o pedaço da TUPLA que ele vai olhar para ordenar.
    # LAMBDA é uma mini-função de uma linha: "receba um 'NÓ'
    # e devolva a posição [0] dele (no caso o F)"
# Depois de reordenado, o FOR pega cada item na FRONTEIRA e exibe
    # na ordem que esta atualmente

fronteira.sort(key=lambda no: no[0])
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print(' ', item)

# ----- PASSO 6: o próximo NÓ a ser expandido -----
# Aqui vamos pegar qual é o próximo nó que será expandido
    # seguindo a sequencia criada com FRONTEIRA
    # e exibir na tela, usando a variavel PROXIMO
proximo = fronteira.pop(0)
print()
print('Próximo NÓ a expandir:', proximo[2], 'com f =', proximo[0])

