"""
Módulo principal del algoritmo de Floyd-Warshall.
Contiene la lógica central para calcular las distancias mínimas
entre todos los pares de nodos en un grafo ponderado.
"""

import math
from typing import List, Tuple, Optional


class FloydWarshall:
    """
    Clase que implementa el algoritmo de Floyd-Warshall para encontrar
    los caminos más cortos entre todos los pares de vértices en un grafo.
    """
    
    def __init__(self, num_vertices: int):
        """
        Inicializa la estructura de datos para el algoritmo.
        
        Args:
            num_vertices: Número de vértices en el grafo.
        """
        self.num_vertices = num_vertices
        # Matriz de distancias inicializada con infinito
        self.distances = [[math.inf] * num_vertices for _ in range(num_vertices)]
        # Matriz de predecesores para reconstruir caminos
        self.predecessors = [[None] * num_vertices for _ in range(num_vertices)]
        
        # Distancia de un nodo a sí mismo es 0
        for i in range(num_vertices):
            self.distances[i][i] = 0
            self.predecessors[i][i] = i
        
        # Historial de pasos para visualización
        self.history = []
    
    def add_edge(self, u: int, v: int, weight: float):
        """
        Agrega una arista dirigida con peso al grafo.
        
        Args:
            u: Vértice de origen.
            v: Vértice de destino.
            weight: Peso de la arista.
        """
        self.distances[u][v] = weight
        self.predecessors[u][v] = u
    
    def _record_step(self, k: int, i: int, j: int, old_dist: float, new_dist: float, updated: bool):
        """
        Registra un paso del algoritmo para visualización posterior.
        
        Args:
            k: Vértice intermediario actual.
            i: Vértice de origen.
            j: Vértice de destino.
            old_dist: Distancia anterior antes de la actualización.
            new_dist: Nueva distancia después de la actualización.
            updated: Indica si se realizó una actualización.
        """
        self.history.append({
            'k': k,
            'i': i,
            'j': j,
            'old_dist': old_dist if old_dist != math.inf else float('inf'),
            'new_dist': new_dist if new_dist != math.inf else float('inf'),
            'updated': updated,
            'distances_snapshot': [row[:] for row in self.distances],
            'predecessors_snapshot': [row[:] for row in self.predecessors]
        })
    
    def compute(self) -> Tuple[List[List[float]], List[List[Optional[int]]]]:
        """
        Ejecuta el algoritmo de Floyd-Warshall completo.
        
        Returns:
            Tupla con (matriz de distancias, matriz de predecesores).
        """
        self.history = []  # Reiniciar historial
        
        n = self.num_vertices
        
        # Triple bucle anidado del algoritmo Floyd-Warshall
        # k: vértice intermediario
        for k in range(n):
            # i: vértice de origen
            for i in range(n):
                # j: vértice de destino
                for j in range(n):
                    # Distancia actual de i a j
                    old_dist = self.distances[i][j]
                    
                    # Distancia de i a k más distancia de k a j
                    dist_via_k = self.distances[i][k] + self.distances[k][j]
                    
                    # Verificar si el camino pasando por k es más corto
                    if dist_via_k < old_dist:
                        # Actualizar distancia y predecesor
                        self.distances[i][j] = dist_via_k
                        self.predecessors[i][j] = self.predecessors[k][j]
                        
                        # Registrar este paso
                        self._record_step(k, i, j, old_dist, dist_via_k, True)
                    else:
                        # Registrar paso sin actualización
                        self._record_step(k, i, j, old_dist, old_dist, False)
        
        return self.distances, self.predecessors
    
    def get_path(self, source: int, destination: int) -> List[int]:
        """
        Reconstruye el camino más corto entre dos vértices.
        
        Args:
            source: Vértice de origen.
            destination: Vértice de destino.
            
        Returns:
            Lista de vértices en el camino más corto.
        """
        if self.predecessors[source][destination] is None:
            return []
        
        path = []
        current = destination
        
        while current is not None and current != source:
            path.append(current)
            current = self.predecessors[source][current]
        
        if current == source:
            path.append(source)
        
        path.reverse()
        return path
    
    def has_negative_cycle(self) -> bool:
        """
        Verifica si existe un ciclo negativo en el grafo.
        
        Returns:
            True si existe un ciclo negativo, False en caso contrario.
        """
        for i in range(self.num_vertices):
            if self.distances[i][i] < 0:
                return True
        return False
    
    def get_history(self) -> List[dict]:
        """
        Obtiene el historial de pasos del algoritmo.
        
        Returns:
            Lista de diccionarios con información de cada paso.
        """
        return self.history
