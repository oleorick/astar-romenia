# 🗺️ astar-romenia — Busca A* em Python

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Versão-v1.0-198754)
![Disciplina](https://img.shields.io/badge/Engenharia%20de%20Software-FATEC-0D6EFD)

Implementação passo a passo do algoritmo de **Busca A\*** (*A-Star*) em Python para encontrar o caminho de menor custo entre **Arad** e **Bucareste** no mapa rodoviário da Romênia, desenvolvido em **6 fases + 6 desafios** na disciplina de Engenharia de Software.

> **Aluno:** Leonardo Henrique Alves  
> **Professor Responsável:** Arnaldo Napolitano Sanchez  
> **Referência:** RUSSELL, S.; NORVIG, P. *Inteligência Artificial*. 3. ed. Rio de Janeiro: Elsevier, 2013 (Capítulo 3 — Figuras 3.2, 3.22 e 3.24).

---

## 🎯 A ideia do algoritmo A*

O algoritmo avalia cada cidade candidata $n$ usando a função de custo estimado:

$$f(n) = g(n) + h(n)$$

* **$g(n)$ — Custo real acumulado:** quilômetros já percorridos desde a origem até a cidade $n$.
* **$h(n)$ — Heurística:** distância em linha reta de $n$ até Bucareste (estimativa admissível).
* **$f(n)$ — Custo total estimado:** estimativa do caminho completo passando por $n$.

A cada rodada, o A* mantém uma **fronteira** (fila de espera ordenada pelo menor $f$) e um conjunto de **explorados** (`set`) para evitar ciclos. O **teste de objetivo é feito ao retirar o nó da fronteira** — e não ao gerá-lo —, o que garante o encontro do caminho ótimo.

---

## 🔄 Fluxograma do algoritmo A* (Diagrama de Atividade)

```mermaid
flowchart TD
    A([Início]) --> B["Cria fronteira com nó inicial<br/>(f, g=0, inicio, [inicio])<br/>e explorados = set()"]
    B --> C{"fronteira<br/>não vazia?"}
    C -- Não --> D(["Retorna (None, inf)<br/>Sem caminho"])
    C -- Sim --> E["Ordena fronteira pelo menor f<br/>e retira primeiro nó com pop(0)"]
    E --> F{"cidade == objetivo?"}
    F -- Sim --> G(["Retorna (caminho, g)<br/>Caminho ótimo encontrado"])
    F -- Não --> H{"cidade em<br/>explorados?"}
    H -- Sim --> C
    H -- Não --> I["Adiciona cidade em explorados"]
    I --> J["Para cada vizinho não explorado:<br/>novo_g = g + custo_estrada<br/>novo_f = novo_g + h(vizinho)<br/>adiciona filho na fronteira"]
    J --> C
```

---

## 🌳 Árvore de busca gerada (Arad → Bucharest)

Os números indicam a **ordem de expansão** (1 a 6). Em verde, o caminho ótimo encontrado; em vermelho tracejado, o caminho subótimo por Fagaras que entra na fronteira na iteração 4 mas nunca chega a ser expandido porque $418 < 450$.

```mermaid
flowchart TD
    N1["1. Arad<br/>f = 366"] --> N2["2. Sibiu<br/>f = 393"]
    N1 --> T["Timisoara<br/>f = 447"]
    N1 --> Z["Zerind<br/>f = 449"]

    N2 --> O["Oradea<br/>f = 671"]
    N2 --> N4["4. Fagaras<br/>f = 415"]
    N2 --> N3["3. Rimnicu Vilcea<br/>f = 413"]

    N4 --> B450["Bucharest<br/>f = 450 (não retirado)"]
    N3 --> C526["Craiova<br/>f = 526"]
    N3 --> N5["5. Pitesti<br/>f = 417"]

    N5 --> N6["6. Bucharest<br/>f = 418 (objetivo!)"]
    N5 --> C615["Craiova<br/>f = 615"]

    style N1 fill:#d4edda,stroke:#198754,stroke-width:2px,color:#000
    style N2 fill:#d4edda,stroke:#198754,stroke-width:2px,color:#000
    style N3 fill:#d4edda,stroke:#198754,stroke-width:2px,color:#000
    style N5 fill:#d4edda,stroke:#198754,stroke-width:2px,color:#000
    style N6 fill:#d4edda,stroke:#198754,stroke-width:3px,color:#000
    style B450 fill:#f8d7da,stroke:#dc3545,stroke-dasharray: 5 5,color:#000
```

---

## 📊 Rastro completo, iteração por iteração

| # | Nó expandido | $g(n)$ | $h(n)$ | $f(n)$ | Fronteira após expansão (ordenada por $f$) |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 1 | **Arad** | 0 | 366 | **366** | Sibiu(393), Timisoara(447), Zerind(449) |
| 2 | **Sibiu** | 140 | 253 | **393** | Rimnicu Vilcea(413), Fagaras(415), Timisoara(447), Zerind(449), Oradea(671) |
| 3 | **Rimnicu Vilcea** | 220 | 193 | **413** | Fagaras(415), Pitesti(417), Timisoara(447), Zerind(449), Craiova(526), Oradea(671) |
| 4 | **Fagaras** | 239 | 176 | **415** | Pitesti(417), Timisoara(447), Zerind(449), Bucharest(450), Craiova(526), Oradea(671) |
| 5 | **Pitesti** | 317 | 100 | **417** | Bucharest(418), Timisoara(447), Zerind(449), Bucharest(450), Craiova(526), Craiova(615), Oradea(671) |
| 6 | **Bucharest** | 418 | 0 | **418** | *(objetivo encontrado — fim da busca)* |

### Resultado principal
* **Caminho ótimo:** `Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest`
* **Custo total:** `418 km` em `4 passos` *(conferido automaticamente contra a Figura 3.24 do livro)*

---

## ⚖️ Comparativo dos algoritmos (Desafios 5 e 6)

Nos arquivos `desafio5.py` e `desafio6.py`, comparamos o A* com duas outras estratégias de busca no mesmo mapa (Arad → Bucharest):

| Estratégia | Critério de ordenação | Caminho encontrado | Custo | Iterações | Observação |
| :--- | :---: | :--- | :-: | :-: | :--- |
| **Busca A\*** | $f(n) = g(n) + h(n)$ | Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest | **418 km** | **6** | Ótimo e eficiente |
| **Busca Gulosa** | Apenas $h(n)$ | Arad → Sibiu → Fagaras → Bucharest | 450 km | — | Apressada; cai na armadilha de Fagaras |
| **Custo Uniforme** | Apenas $g(n)$ ($h=0$) | Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest | **418 km** | 14 | Acha o ótimo, mas trabalha mais que o dobro |

---

## 🏗️ Arquitetura do projeto (Diagrama de Pacotes)

Os dados do problema ficam isolados em `mapa.py`, e cada fase e desafio é um script independente que importa esses dados. O arquivo final `a_estrela.py` usa `if __name__ == '__main__':`, permitindo reutilizar a função `busca_a_estrela()` em outros módulos (como `desafio6.py`).

```mermaid
flowchart LR
    subgraph Dados["Módulo de Dados"]
        M["mapa.py<br/>mapa_romenia (dict)<br/>heuristica_bucareste (dict)"]
    end

    subgraph Fases["Fases do Roteiro"]
        F1["fase1_explorar.py"]
        F2["fase2_caminhos.py"]
        F3["fase3_fronteira.py"]
        F4["fase4_expandir.py"]
        F5["fase5_busca.py"]
        F6["a_estrela.py"]
    end

    subgraph Desafios["Desafios"]
        D1["desafio1.py"]
        D2["desafio2.py"]
        D3["desafio3.py"]
        D4["desafio4.py"]
        D5["desafio5.py"]
        D6["desafio6.py"]
    end

    F1 & F2 & F3 & F4 & F5 & F6 -. import .-> M
    D1 & D2 & D3 & D4 & D5 & D6 -. import .-> M
    D6 -. import .-> F6
```

### Evolução por fases e desafios

| Arquivo | Etapa | Conceitos principais |
| :--- | :--- | :--- |
| `mapa.py` | Fase 1 | Grafo não dirigido (`dict` de `list` de `tuple`) e heurística $h(n)$ |
| `fase1_explorar.py` | Fase 1 | Acesso por chave/índice, `len()`, `for` com desempacotamento, f-strings |
| `desafio1.py` | Desafios 1 | Filtragem de cidades por grau, heurística $< 200$ e maior estrada |
| `fase2_caminhos.py` | Fase 2 | Funções (`def`/`return`), custo de caminho e tabela de $g(n)$, $h(n)$ e $f(n)$ |
| `desafio2.py` | Desafios 2 | Custo de rota longa (733 km) e ponto em que $f(n)$ ultrapassa 418 |
| `fase3_fronteira.py` | Fase 3 | Nó de busca `(f, g, cidade, caminho)`, `append`, `pop(0)`, `sort` + `lambda` |
| `desafio3.py` | Desafios 3 | Expansão manual de Sibiu e teste de ordenação por $g(n)$ |
| `fase4_expandir.py` | Fase 4 | Função `expandir()`, conjunto `explorados` (`set`), `in` e `continue` |
| `desafio4.py` | Desafio 4 | Execução em 6 rodadas demonstrando a necessidade do teste de objetivo |
| `fase5_busca.py` | Fase 5 | Laço `while fronteira`, teste de objetivo ao retirar o nó e `float('inf')` |
| `desafio5.py` | Desafios 5 | Comparação prática com Busca Gulosa (450 km) e Custo Uniforme (418 km) |
| `a_estrela.py` | Fase 6 | Parâmetros genéricos (`grafo`, `heuristica`, `mostrar`), `dict.get()`, `main()` |
| `desafio6.py` | Desafios 6 | Heurística zerada (14 iterações), novas origens e contagem de voltas do `while` |

---

## ▶️ Como executar

**Pré-requisito:** Python 3 instalado.

```bash
# 1. Clone o repositório
git clone [https://github.com/oleorick/astar-romenia.git](https://github.com/oleorick/astar-romenia.git)
cd astar-romenia

# 2. Execute o programa principal (com rastro completo e conferência automática)
python a_estrela.py

# 3. (Opcional) Execute os testes comparativos da Fase 6
python desafio6.py
```

---

## 🔀 Fluxo de versionamento (Git & GitHub)

Todo o desenvolvimento foi organizado seguindo boas práticas de versionamento:
* Nenhuma alteração foi commitada diretamente na `main`.
* Cada fase, desafio e revisão de documentação foi desenvolvido em sua própria branch (`feat/...`, `docs/...`) e integrado à `main` via **Pull Request** no GitHub.
* Versão final marcada com a tag **`v1.0`**.