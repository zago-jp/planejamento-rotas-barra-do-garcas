"""Mediana apenas da busca no mapa distribuído com o projeto."""
from math import isclose
from statistics import median
from time import perf_counter

from a_start import AStar
from map_util import create_bg_map, location_from_tag
from route_problem import ShortestPathProblem
from ucs import UniformCostSearch


def main():
    city = create_bg_map()
    start = location_from_tag("landmark=ufmt-biblioteca", city)
    for name in ("madre-marta", "aguas_quentes", "prefeitura"):
        end = location_from_tag("landmark=" + name, city)
        if start is None or end is None:
            raise ValueError(f"Ponto ausente para {name}")
        problem = ShortestPathProblem(start, end, city)
        reference = None
        for algorithm in (UniformCostSearch, AStar):
            samples = []
            for _ in range(5):
                search = algorithm()
                begin = perf_counter()
                search.solve(problem)
                samples.append(1000 * (perf_counter() - begin))
                if reference is None:
                    reference = search.path_cost
                if search.path_cost is None or not isclose(reference, search.path_cost, abs_tol=0.01):
                    raise ValueError(f"Verifique o custo para {name}")
            print(f"ROTA {name} {algorithm.__name__} {reference:.2f} m "
                  f"{search.num_states_explored} estados {median(samples):.2f} ms")


if __name__ == "__main__":
    main()
