import argparse
from time import perf_counter

from map_util import create_bg_map, location_from_tag, print_path
from route_problem import ShortestPathProblem
from ucs import UniformCostSearch
from a_start import AStar


if __name__ == "__main__":
    
    parser = argparse.ArgumentParser(description="Calcular a rota da Biblioteca da UFMT até Madre Marta.")
    parser.add_argument("--algoritmo", choices=("ucs", "astar"), default="ucs")
    parser.add_argument("--sem-mapa", action="store_true", help="Exibir o resumo sem abrir o mapa ou gravar o trajeto.")
    args = parser.parse_args()

    # Cria o mapa de Barra do Garças
    city_map = create_bg_map()
    
    # Define os pontos inicial e final do exemplo
    start = location_from_tag("landmark=ufmt-biblioteca", city_map)
    end = location_from_tag("landmark=madre-marta", city_map)
    
    # Cria o problema de menor caminho
    problem = ShortestPathProblem(start_location=start, end_location=end, city_map=city_map)
    
    busca = UniformCostSearch() if args.algoritmo == "ucs" else AStar()
    inicio = perf_counter()
    busca.solve(problem)
    duracao = perf_counter() - inicio
    if busca.path_cost is None:
        raise SystemExit("Nenhuma rota encontrada.")

    print(f"Algoritmo: {args.algoritmo} | Custo: {busca.path_cost:.2f} m | "
          f"Estados explorados: {busca.num_states_explored} | Busca: {duracao * 1000:.2f} ms")
    if not args.sem_mapa:
        caminho = [start] + busca.actions
        print_path(caminho, [], city_map)
        from visualization import plot_map
        plot_map(city_map, caminho, waypoint_tags=[], map_name="Shortest Path Visualization")
