# Planejamento de rotas em Barra do Garças

Projeto da disciplina de Inteligência Artificial da UFMT. Usa dados viários do OpenStreetMap para estudar duas estratégias de busca de menor caminho e exibir o trajeto em um mapa interativo.

- **UCS (busca de custo uniforme)** prioriza o custo acumulado `g(n)`.
- **A\*** prioriza `g(n) + h(n)`, com uma estimativa de distância geográfica em linha reta até o destino.
- **Rotas com paradas** calculam um caminho para cada trecho consecutivo, mantendo a ordem escolhida pelo usuário.

![Mapa do trajeto calculado pelo A* entre a Biblioteca da UFMT e Madre Marta](docs/rota-biblioteca-madre-marta.svg)

## Instalação

Com Python 3.12 ou superior, execute a partir da raiz:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

No PowerShell, ative o ambiente com `.\.venv\Scripts\Activate.ps1` no lugar de `source`.

## Execução

| Modo | Comando |
| --- | --- |
| Rota de exemplo com origem e destino fixos | `python trab-parte1.py` |
| Menu interativo para escolher origem, paradas e algoritmo | `python trab-parte2.py` |
| Abrir o mapa com o trajeto de exemplo do JSON | `python visualization.py --path-file path.json` |

**Rota com paradas.** No menu, use **1** para escolher a origem e **2** para inserir cada parada. A última parada é o destino. Use **4 → 2** para selecionar A* e **0** para calcular a rota e abrir o mapa.

**Rota fixa.** O comando padrão calcula a rota da Biblioteca da UFMT até Madre Marta com UCS, salva `path.json` e abre o mapa. Use `--algoritmo astar` para selecionar A*. A opção `--sem-mapa` exibe apenas o resumo, sem criar ou alterar `path.json`.

No PowerShell, a partir da raiz, os comandos abaixo comparam a mesma rota sem abrir uma janela:

```powershell
.\.venv\Scripts\python.exe trab-parte1.py --algoritmo ucs --sem-mapa
.\.venv\Scripts\python.exe trab-parte1.py --algoritmo astar --sem-mapa
```

Cada linha informa o algoritmo, o custo em metros, os estados explorados e a duração de `solve` em milissegundos. O cronômetro exclui a leitura do PBF e a renderização. Para comparar tempos, repita cada comando no mesmo ambiente e use a mediana.

Na [execução de referência](https://github.com/zago-jp/planejamento-rotas-barra-do-garcas/actions/runs/46728161361), UCS encontrou a rota de **6.458,25 m** após explorar **5.530 estados**. A* encontrou o mesmo custo explorando **653 estados**.

## Teste dos algoritmos

Execute `python -m unittest discover -s tests -v`. O grafo do teste dá custo 8 à aresta direta de A até C e custo 3 ao caminho A → B → C. A suíte verifica os estados, as ações e o custo para os dois algoritmos, incluindo regressões do menu e rotas com paradas. Instale as dependências de `requirements.txt` antes de executar a suíte.

## Estrutura

| Arquivo | Papel |
| --- | --- |
| [`ucs.py`](ucs.py) e [`a_start.py`](a_start.py) | Algoritmos de busca |
| [`trab-parte1.py`](trab-parte1.py) e [`trab-parte2.py`](trab-parte2.py) | Busca ponto a ponto e busca com paradas |
| [`map_util.py`](map_util.py) e [`data/`](data/) | Leitura do mapa em formato PBF, construção do grafo e pontos de interesse |
| [`visualization.py`](visualization.py) | Visualização com Plotly |
| [Relatório acadêmico](Relatório_Trabalho_IA_2026.pdf) | Metodologia e resultados do trabalho original |

Dados cartográficos de [OpenStreetMap](https://www.openstreetmap.org/copyright).

## Busca por trechos e medições

O menu proposto no [PR #1](https://github.com/zago-jp/planejamento-rotas-barra-do-garcas/pull/1) e as validações do #3 se encontram na parte 2. Cada par consecutivo usa o mesmo problema da parte 1 em **route_problem.py**. A ordem é a informada pelo usuário. Se faltar um trecho, a execução termina antes de exportar. Um arquivo de uma execução anterior pode permanecer no disco.

UCS ordena por custo acumulado. A* soma a distância geográfica até a meta, limite inferior quando as arestas medem trajetos físicos em metros. Com fila binária e heurística consistente, o custo usual por trecho é O((V + E) log V) e a memória do grafo e da fronteira é O(V + E). A* pode visitar menos estados.

Execute `python benchmark.py` na raiz para comparar cinco buscas por algoritmo e destino a partir da biblioteca. O programa verifica os custos e informa a mediana em ms sem ler o mapa ou desenhar dentro do intervalo. Dados © [colaboradores do OpenStreetMap](https://www.openstreetmap.org/copyright), ODbL.
