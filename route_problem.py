from typing import Iterator

from map_util import CityMap, compute_distance
from search_base import SearchProblem, State


class ShortestPathProblem(SearchProblem):
    # Construtor
    def __init__(self, start_location: str, end_location: str, city_map: CityMap):
        # Inicializa o problema com estado inicial e estado objetivo
        super().__init__(initial_state=State(start_location), goal_state=State(end_location))
        self.city_map = city_map        # Mapa com distâncias e coordenadas geográficas

    # Gera os sucessores do estado atual
    def successors(self, state: State) -> Iterator[tuple[State, str, float]]:
        # Percorre todos os vizinhos conectados ao local atual
        for neighbor, distance in self.city_map.distances.get(state.location, {}).items():
            
            # Retorna o próximo estado, a ação e o custo do deslocamento
            yield State(location=neighbor), neighbor, distance
        
    # h(n) = distância em linha reta entre o estado atual e o objetivo
    def h(self, state: State) -> float:
        # Coordenadas do estado atual
        geo_actual = self.city_map.geo_locations[state.location]
        
        # Coordenadas do estado objetivo
        geo_goal  = self.city_map.geo_locations[self.goal_state.location]
        
        # Estimativa heurística baseada na distância geográfica
        return compute_distance(geo_actual, geo_goal)

#---------------- Testes e visualização dos resultados ---------------#
