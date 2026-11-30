# -*- coding: utf-8 -*-
# fase4_expandir.py — Fase 4: transformar a expansão em função e repetir à mão.
# Rode com: python fase4_expandir.py

# ----- PASSO 1: importar os dados -----
from mapa import mapa_romenia, heuristica_bucareste

# ----- PASSO 2: função que mostra a fronteira de forma resumida -----
# DEF é uma FUNÇÃO > uma receita que o programa guarda seus comandos
    # e só executa quando é chamado de outra parte do código.
# Aqui criamos uma FUNÇÃO para desempacotar os NÓS de FRONTEIRA e exibir na tela

def mostrar_fronteira(fronteira):
    """Imprime cada nó da fronteira como Cidade(f=...)."""
    #
    # Criamos a FUNÇÃO MOSTRAR_FRONTEIRA e definimos a variável
        # FRONTEIRA dentro dela
    partes = []
        # cria a variavel PARTES e define ela como uma LISTA
            # porém vázia, que será incrementada no futuro
    for f, g, cidade, caminho in fronteira:
            # iniciado o loop e desempacotado o nó
        partes.append(f'{cidade}(f={f})')
            # aqui o APPEND serve para incrementar a LISTA
                # vazia dentro de PARTES
    print('  fronteira:', ', '.join(partes))
        # e o acima exibe a LISTA de PARTES

# ----- PASSO 3: função que expande um nó -----

def expandir(no, explorados):
    # Aqui vamos criar outra FUNÇÃO para expandir os NÓS,
        # consultar e pular com CONTINUE quem já está lá,
        # usando IF que fala pro python comparar com SIM ou NÃO
    """Devolve a lista de nós filhos, pulando cidades já exploradas."""
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho in explorados:
            continue
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return filhos

# ----- PASSO 4: preparar a fronteira e o conjunto de explorados -----
# Aqui vamos criar as variaveis INICIO e definir seu valor ARAD
    # e também criar as variaveis FRONTEIRA e EXPLORADOS para
    # as FUNÇÕES criadas acima e definir o valor delas
inicio = 'Arad'
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
explorados = set()
    # SET cria um conjunto vazio dentro de explorados, sem repetições
        # e sem ordem, só para anotqar quais cidades já foram expandidas
        # e fazer um check rápido com IN dentro de IF

# ----- PASSO 5: repetir três rodadas à mão (ainda sem while) -----
    # Aqui vamos repetir 3x as rodadas, manualmente
        # e expandir os filhos
        # fronteira.sort(key=lambda no: no[0]): reorganiza a própria LISTA >
            # > FRONTEIRA do menor para o maior, olhando para a posição [0]
            # de cada nó (o f). Assim, o nó mais promissor (menor f)
            # sempre vai para o começo da fila para o pop(0) tirar.
            # lista.sort() só funciona em listas e modifica a própria lista no lugar.
        #explorados.add(cidade): coloca o nome da cidade dentro do conjunto
            # (set) explorados para registrar que ela já foi expandida.
            # É o "equivalente" do .append() das listas, só que para
            # conjuntos — e se a cidade já estiver lá, ele não duplica.
        # sorted(explorados): como o set não tem ordem fixa, sorted()
            # pega os itens dele e devolve uma lista nova em ordem
            # alfabética, só para a impressão no print ficar organizada e fácil de ler.
        # sorted(...) funciona em qualquer coleção (inclusive set),
            # não muda o conjunto original e devolve uma lista nova ordenada.
        # fronteira = fronteira + expandir(no, explorados) — o + junta
            # a lista que já estava na fronteira com a lista de filhos
            # devolvida pela função expandir.)

for rodada in [1, 2, 3]:
    fronteira.sort(key=lambda no: no[0])
    no = fronteira.pop(0)
    cidade = no[2]
    explorados.add(cidade)
    print(f'Rodada {rodada}: expandindo {cidade} (f={no[0]}, g={no[1]})')
    fronteira = fronteira + expandir(no, explorados)
    mostrar_fronteira(fronteira)
    print('  explorados:', sorted(explorados))
    print()