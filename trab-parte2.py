from map_util import create_bg_map, location_from_tag, location_from_tag_id, print_path
from route_problem import ShortestPathProblem
from view import Menu
from ucs import UniformCostSearch
from a_start import AStar


class WaypointsShortestPathProblem(ShortestPathProblem):
    """Mantém a assinatura da segunda atividade para cada trecho."""

    def __init__(self, start_state, goal_state, city_map):
        super().__init__(start_state, goal_state, city_map)


def ler_opcao():
    try:
        return int(input(""))
    except ValueError:
        print("Digite um número válido.")
        return None


def selecionar_ponto(menu, city_map):
    menu.show_menu_dot()
    indice = ler_opcao()
    if indice is None or indice == 0:
        return None
    ponto = location_from_tag_id(indice, city_map)
    if ponto is None:
        print("Ponto fora da lista.")
        return None
    nome = ponto["landmark"]
    localizacao = location_from_tag(f"landmark={nome}", city_map)
    if localizacao is None:
        print(f"Ponto sem correspondência no mapa: {nome}.")
        return None
    return indice, nome, localizacao


def calcular_rota(city_map, pontos, solver):
    caminho = [pontos[0][1]]
    for (origem, inicio), (destino, fim) in zip(pontos, pontos[1:]):
        solver.solve(WaypointsShortestPathProblem(inicio, fim, city_map))
        if solver.path_cost is None:
            raise ValueError(f"Trecho inalcançável: {origem} → {destino}.")
        caminho.extend(solver.actions)
    return caminho


def main():
    city_map = create_bg_map()
    menu = Menu()
    origem = None
    paradas = []
    while True:
        menu.show_menu()
        try:
            opcao = ler_opcao()
            if opcao == 0:
                break
            if opcao in (1, 2):
                ponto = selecionar_ponto(menu, city_map)
                if ponto is None:
                    continue
                indice, nome, localizacao = ponto
                if opcao == 1:
                    origem = (nome, localizacao)
                    menu.option = indice
                else:
                    paradas.append((nome, localizacao))
                    menu.waypoints_travelling.append(nome)
            elif opcao == 3:
                menu.show_route()
                print("Deseja remover um ponto? (0 para cancelar)")
                indice = ler_opcao()
                if indice not in (None, 0):
                    if 1 <= indice <= len(paradas):
                        paradas.pop(indice - 1)
                        menu.waypoints_travelling.pop(indice - 1)
                        print("Ponto removido com sucesso.")
                    else:
                        print("Parada fora da lista.")
            elif opcao == 4:
                menu.show_menu_algorithm()
                indice = ler_opcao()
                if indice in (1, 2):
                    menu.algorithm = "ucs" if indice == 1 else "astar"
                elif indice not in (None, 0):
                    print("Opção inválida.")
            elif opcao is not None:
                print("Selecione uma opção válida.")
        except EOFError:
            raise SystemExit("Entrada encerrada.") from None

    if origem is None or not paradas:
        raise SystemExit("Rota incompleta. Configure um ponto de início e ao menos uma parada.")

    solver = UniformCostSearch() if menu.algorithm == "ucs" else AStar()
    try:
        caminho = calcular_rota(city_map, [origem] + paradas, solver)
    except ValueError as erro:
        raise SystemExit(str(erro)) from None

    print_path(caminho, [], city_map)
    from visualization import plot_map
    plot_map(city_map, caminho, waypoint_tags=[], map_name="Shortest Path Visualization")


if __name__ == "__main__":
    main()
