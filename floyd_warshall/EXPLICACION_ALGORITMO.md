# Algoritmo de Floyd-Warshall - Explicación Detallada

## Índice

1. [Introducción](#introducción)
2. [Descripción del Algoritmo](#descripción-del-algoritmo)
3. [Complejidad Computacional](#complejidad-computacional)
4. [Implementación en Python](#implementación-en-python)
5. [Ejemplo Paso a Paso](#ejemplo-paso-a-paso)
6. [Casos de Uso](#casos-de-uso)
7. [Limitaciones](#limitaciones)

---

## Introducción

El **algoritmo de Floyd-Warshall** es un algoritmo clásico de programación dinámica utilizado para encontrar los caminos más cortos entre todos los pares de vértices en un grafo ponderado. Fue desarrollado por Robert Floyd y Stephen Warshall en 1962.

A diferencia del algoritmo de Dijkstra, que encuentra el camino más corto desde un solo origen, Floyd-Warshall calcula las distancias mínimas entre **todos los pares** de nodos en una sola ejecución.

### Características Principales

- ✅ Funciona con grafos dirigidos y no dirigidos
- ✅ Maneja pesos positivos y negativos (pero no ciclos negativos)
- ✅ Detecta la presencia de ciclos negativos
- ✅ Implementación sencilla y elegante
- ✅ Ideal para grafos densos o cuando se necesitan todas las distancias

---

## Descripción del Algoritmo

### Idea Fundamental

El algoritmo se basa en el siguiente principio de programación dinámica:

> Para cada par de vértices (i, j), consideramos si existe un camino más corto que pase por un vértice intermediario k.

La relación de recurrencia es:

```
d[i][j] = min(d[i][j], d[i][k] + d[k][j])
```

Donde:
- `d[i][j]` es la distancia mínima del vértice i al vértice j
- `k` es el vértice intermediario que estamos considerando

### Estructura del Algoritmo

El algoritmo utiliza tres bucles anidados:

1. **Bucle externo (k)**: Itera sobre cada vértice como posible intermediario
2. **Bucle medio (i)**: Itera sobre cada vértice como origen
3. **Bucle interno (j)**: Itera sobre cada vértice como destino

### Pseudocódigo

```
ALGORITMO FloydWarshall(Grafo G):
    n = número de vértices en G
    
    // Inicializar matriz de distancias
    PARA i DESDE 0 HASTA n-1 HACER:
        PARA j DESDE 0 HASTA n-1 HACER:
            SI i == j ENTONCES:
                d[i][j] = 0
            SI EXISTE arista (i, j) ENTONCES:
                d[i][j] = peso(i, j)
            SINO:
                d[i][j] = ∞
    
    // Triple bucle principal
    PARA k DESDE 0 HASTA n-1 HACER:
        PARA i DESDE 0 HASTA n-1 HACER:
            PARA j DESDE 0 HASTA n-1 HACER:
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    
    RETORNAR d
```

---

## Complejidad Computacional

### Análisis de Tiempo

| Caso | Complejidad | Explicación |
|------|-------------|-------------|
| Mejor caso | O(n³) | Siempre ejecuta los tres bucles completos |
| Caso promedio | O(n³) | Independiente de la estructura del grafo |
| Peor caso | O(n³) | Siempre ejecuta los tres bucles completos |

Donde **n** es el número de vértices en el grafo.

### Análisis de Espacio

| Tipo | Complejidad | Explicación |
|------|-------------|-------------|
| Espacio auxiliar | O(n²) | Para almacenar la matriz de distancias |
| Con reconstrucción | O(n²) | Matriz adicional de predecesores |

---

## Implementación en Python

### Estructura del Código

Nuestra implementación está segmentada en tres archivos principales:

1. **`algorithm.py`**: Contiene la lógica central del algoritmo
2. **`visualizer.py`**: Proporciona la visualización interactiva
3. **`main.py`**: Script de ejecución con ejemplos

### Código del Algoritmo Principal (`algorithm.py`)

```python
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
    
    def _record_step(self, k: int, i: int, j: int, 
                     old_dist: float, new_dist: float, updated: bool):
        """
        Registra un paso del algoritmo para visualización posterior.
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
        
        # ============================================
        # TRIPLE BUCLE ANIDADO DEL ALGORITMO
        # ============================================
        
        # k: vértice intermediario que consideramos
        for k in range(n):
            # i: vértice de origen
            for i in range(n):
                # j: vértice de destino
                for j in range(n):
                    # Distancia actual de i a j (sin pasar por k)
                    old_dist = self.distances[i][j]
                    
                    # Distancia de i a k más distancia de k a j
                    # (camino alternativo pasando por k)
                    dist_via_k = self.distances[i][k] + self.distances[k][j]
                    
                    # ========================================
                    # RELACIÓN DE RECURRENCIA PRINCIPAL
                    # ========================================
                    # Verificar si el camino pasando por k es más corto
                    if dist_via_k < old_dist:
                        # Actualizar distancia y predecesor
                        self.distances[i][j] = dist_via_k
                        self.predecessors[i][j] = self.predecessors[k][j]
                        
                        # Registrar este paso para visualización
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
        
        # Reconstruir camino siguiendo los predecesores
        while current is not None and current != source:
            path.append(current)
            current = self.predecessors[source][current]
        
        if current == source:
            path.append(source)
        
        path.reverse()  # Invertir para obtener orden correcto
        return path
    
    def has_negative_cycle(self) -> bool:
        """
        Verifica si existe un ciclo negativo en el grafo.
        
        Un ciclo negativo existe si algún nodo tiene distancia
        negativa a sí mismo después de ejecutar el algoritmo.
        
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
```

### Explicación Detallada del Código

#### 1. Inicialización (`__init__`)

```python
self.distances = [[math.inf] * num_vertices for _ in range(num_vertices)]
```
- Creamos una matriz n×n inicializada con infinito
- Representa que inicialmente no conocemos ningún camino entre nodos

```python
for i in range(num_vertices):
    self.distances[i][i] = 0
```
- La distancia de un nodo a sí mismo es siempre 0

#### 2. Agregación de Aristas (`add_edge`)

```python
self.distances[u][v] = weight
self.predecessors[u][v] = u
```
- Establecemos el peso directo entre dos nodos
- Guardamos el predecesor para reconstruir caminos

#### 3. Cómputo Principal (`compute`)

El núcleo del algoritmo está en el triple bucle:

```python
for k in range(n):           # Intermediario
    for i in range(n):       # Origen
        for j in range(n):   # Destino
            dist_via_k = self.distances[i][k] + self.distances[k][j]
            if dist_via_k < self.distances[i][j]:
                self.distances[i][j] = dist_via_k
```

**Interpretación de cada iteración:**

- **Iteración k=0**: Consideramos caminos que pasan por el vértice 0
- **Iteración k=1**: Consideramos caminos que pasan por el vértice 1
- ...
- **Iteración k=n-1**: Consideramos caminos que pasan por el vértice n-1

Después de todas las iteraciones, `distances[i][j]` contiene la distancia mínima posible.

#### 4. Reconstrucción de Caminos (`get_path`)

```python
while current is not None and current != source:
    path.append(current)
    current = self.predecessors[source][current]
```
- Seguimos los predecesores desde el destino hasta el origen
- Invertimos el resultado para obtener el camino en orden correcto

#### 5. Detección de Ciclos Negativos (`has_negative_cycle`)

```python
for i in range(self.num_vertices):
    if self.distances[i][i] < 0:
        return True
```
- Si después del algoritmo, algún nodo tiene distancia negativa a sí mismo,
  existe un ciclo negativo alcanzable desde ese nodo.

---

## Ejemplo Paso a Paso

Consideremos el siguiente grafo dirigido con 4 vértices:

```
    Grafo de ejemplo:
    
         3
    A ─────► B
    │        │
    │ 5      │ 1
    ▼        ▼
    D ◄───── C
      ↖     │
        ╲   │ 4
          ╲ │
            ▼
         (D ya mostrado)
    
    Además: D → A con peso 2, D → B con peso 6
```

### Matriz Inicial (antes del algoritmo)

|   | A | B | C | D |
|---|---|---|---|---|
| **A** | 0 | 3 | ∞ | 5 |
| **B** | ∞ | 0 | 1 | ∞ |
| **C** | ∞ | ∞ | 0 | 4 |
| **D** | 2 | 6 | ∞ | 0 |

### Iteración k=0 (usando A como intermediario)

Verificamos si pasar por A mejora algún camino:

- **De D a B**: 
  - Directo: 6
  - Via A: d[D][A] + d[A][B] = 2 + 3 = 5 ✓ MEJOR
  
Actualizamos: d[D][B] = 5

### Iteración k=1 (usando B como intermediario)

Verificamos si pasar por B mejora algún camino:

- **De A a C**: 
  - Directo: ∞
  - Via B: d[A][B] + d[B][C] = 3 + 1 = 4 ✓ MEJOR
  
Actualizamos: d[A][C] = 4

### Iteración k=2 (usando C como intermediario)

Verificamos si pasar por C mejora algún camino:

- **De A a D**: 
  - Directo: 5
  - Via C: d[A][C] + d[C][D] = 4 + 4 = 8 ✗ NO MEJOR
  
- **De B a D**: 
  - Directo: ∞
  - Via C: d[B][C] + d[C][D] = 1 + 4 = 5 ✓ MEJOR
  
Actualizamos: d[B][D] = 5

### Iteración k=3 (usando D como intermediario)

Verificamos si pasar por D mejora algún camino:

- **De C a A**: 
  - Directo: ∞
  - Via D: d[C][D] + d[D][A] = 4 + 2 = 6 ✓ MEJOR
  
- **De C a B**: 
  - Directo: ∞
  - Via D: d[C][D] + d[D][B] = 4 + 5 = 9 ✓ MEJOR
  
Actualizamos: d[C][A] = 6, d[C][B] = 9

### Matriz Final de Distancias

|   | A | B | C | D |
|---|---|---|---|---|
| **A** | 0 | 3 | 4 | 5 |
| **B** | 7 | 0 | 1 | 5 |
| **C** | 6 | 9 | 0 | 4 |
| **D** | 2 | 5 | 6 | 0 |

### Caminos Más Cortos Reconstruidos

- **A → C**: A → B → C (distancia: 4)
- **B → D**: B → C → D (distancia: 5)
- **C → A**: C → D → A (distancia: 6)
- **D → B**: D → A → B (distancia: 5)

---

## Casos de Uso

### Aplicaciones Prácticas

1. **Sistemas de Navegación GPS**
   - Calcular distancias entre todas las intersecciones
   - Útil cuando se necesitan múltiples rutas

2. **Análisis de Redes**
   - Determinar la latencia mínima entre servidores
   - Optimización de rutas en redes de telecomunicaciones

3. **Bioinformática**
   - Alineamiento de secuencias
   - Análisis de redes de interacción proteína-proteína

4. **Economía y Finanzas**
   - Detección de oportunidades de arbitraje (ciclos negativos)
   - Optimización de cadenas de suministro

5. **Compiladores**
   - Análisis de flujo de datos
   - Optimización de código

### Cuándo Usar Floyd-Warshall

✅ **USAR CUANDO:**
- Necesitas todas las distancias entre pares de nodos
- El grafo es denso (muchas aristas)
- El número de vértices es moderado (n < 500)
- Hay pesos negativos (pero sin ciclos negativos)

❌ **NO USAR CUANDO:**
- Solo necesitas caminos desde un origen (usar Dijkstra)
- El grafo es muy grande (n > 1000)
- Existen ciclos negativos alcanzables
- El grafo es disperso y solo necesitas algunas distancias

---

## Limitaciones

### 1. Complejidad Cúbica

O(n³) puede ser prohibitivo para grafos grandes:
- n = 100 → 1,000,000 operaciones
- n = 1000 → 1,000,000,000 operaciones
- n = 10000 → 1,000,000,000,000 operaciones

### 2. Ciclos Negativos

El algoritmo **no funciona correctamente** si existen ciclos negativos alcanzables:
- Las distancias pueden volverse arbitrariamente pequeñas
- Se requiere verificación adicional (`has_negative_cycle()`)

### 3. Consumo de Memoria

Requiere O(n²) de memoria:
- n = 10000 → 100,000,000 entradas
- Puede ser problemático para grafos muy grandes

### Alternativas para Grafos Grandes

| Algoritmo | Mejor Para | Complejidad |
|-----------|------------|-------------|
| **Dijkstra** | Un origen, pesos ≥ 0 | O((V+E)logV) |
| **Bellman-Ford** | Un origen, pesos negativos | O(VE) |
| **Johnson** | Todos los pares, grafo disperso | O(V²logV + VE) |
| **Floyd-Warshall** | Todos los pares, grafo denso | O(V³) |

---

## Conclusión

El algoritmo de Floyd-Warshall es una herramienta fundamental en la teoría de grafos y la optimización combinatoria. Su elegancia radica en su simplicidad conceptual y su capacidad para resolver el problema de todos los pares de caminos más cortos de manera sistemática.

A pesar de sus limitaciones computacionales para grafos muy grandes, sigue siendo ampliamente utilizado en aplicaciones donde:
- El tamaño del grafo es manejable
- Se requieren todas las distancias
- La implementación sencilla es prioritaria

La visualización interactiva incluida en este proyecto permite comprender de manera intuitiva cómo el algoritmo explora progresivamente mejores caminos a través de vértices intermediarios.

---

## Referencias

1. Floyd, R. W. (1962). "Algorithm 97: Shortest Path". Communications of the ACM.
2. Warshall, S. (1962). "A theorem on Boolean matrices". Journal of the ACM.
3. Cormen, T. H., et al. (2009). "Introduction to Algorithms" (3rd ed.). MIT Press.
4. Sedgewick, R., & Wayne, K. (2011). "Algorithms" (4th ed.). Addison-Wesley.
