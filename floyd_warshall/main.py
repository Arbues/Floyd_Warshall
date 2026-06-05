#!/usr/bin/env python3
"""
Script principal para ejecutar la visualización interactiva
del algoritmo de Floyd-Warshall.

Este script demuestra el uso completo del algoritmo con ejemplos
predefinidos y permite la interacción visual paso a paso.
"""

import sys
from algorithm import FloydWarshall
from visualizer import FloydWarshallVisualizer


def create_example_graph_1():
    """
    Crea un grafo de ejemplo clásico con 4 vértices.
    
    Grafo:
        3
    V0 ---> V1
    | ^     |
    | | 2   | 1
    v |     v
    V3 <--- V2
        4
    
    Returns:
        Tupla con (número de vértices, instancia de FloydWarshall, etiquetas).
    """
    num_vertices = 4
    fw = FloydWarshall(num_vertices)
    labels = ['A', 'B', 'C', 'D']
    
    # Agregar aristas
    fw.add_edge(0, 1, 3)   # A -> B con peso 3
    fw.add_edge(0, 3, 5)   # A -> D con peso 5
    fw.add_edge(1, 2, 1)   # B -> C con peso 1
    fw.add_edge(2, 3, 4)   # C -> D con peso 4
    fw.add_edge(3, 0, 2)   # D -> A con peso 2
    fw.add_edge(3, 1, 6)   # D -> B con peso 6
    
    return num_vertices, fw, labels


def create_example_graph_2():
    """
    Crea un grafo más complejo con 5 vértices.
    
    Returns:
        Tupla con (número de vértices, instancia de FloydWarshall, etiquetas).
    """
    num_vertices = 5
    fw = FloydWarshall(num_vertices)
    labels = ['V0', 'V1', 'V2', 'V3', 'V4']
    
    # Agregar aristas
    fw.add_edge(0, 1, 3)
    fw.add_edge(0, 2, 8)
    fw.add_edge(0, 4, -4)
    fw.add_edge(1, 3, 1)
    fw.add_edge(1, 4, 7)
    fw.add_edge(2, 1, 4)
    fw.add_edge(3, 0, 2)
    fw.add_edge(3, 2, -5)
    fw.add_edge(4, 3, 6)
    
    return num_vertices, fw, labels


def create_custom_graph(edges: list, num_vertices: int, labels: list = None):
    """
    Crea un grafo personalizado basado en aristas proporcionadas.
    
    Args:
        edges: Lista de tuplas (origen, destino, peso).
        num_vertices: Número total de vértices.
        labels: Etiquetas opcionales para los vértices.
    
    Returns:
        Tupla con (número de vértices, instancia de FloydWarshall, etiquetas).
    """
    fw = FloydWarshall(num_vertices)
    
    for u, v, w in edges:
        fw.add_edge(u, v, w)
    
    if labels is None:
        labels = [f"V{i}" for i in range(num_vertices)]
    
    return num_vertices, fw, labels


def run_interactive_demo():
    """
    Ejecuta la demostración interactiva completa del algoritmo.
    """
    print("=" * 60)
    print("DEMOSTRACIÓN INTERACTIVA DEL ALGORITMO DE FLOYD-WARSHALL")
    print("=" * 60)
    print()
    
    # Crear grafo de ejemplo
    print("Creando grafo de ejemplo con 4 vértices...")
    num_vertices, fw, labels = create_example_graph_1()
    
    print(f"Grafo creado con {num_vertices} vértices: {labels}")
    print("\nAristas del grafo:")
    print("  A -> B (peso: 3)")
    print("  A -> D (peso: 5)")
    print("  B -> C (peso: 1)")
    print("  C -> D (peso: 4)")
    print("  D -> A (peso: 2)")
    print("  D -> B (peso: 6)")
    print()
    
    # Ejecutar el algoritmo
    print("Ejecutando algoritmo de Floyd-Warshall...")
    distances, predecessors = fw.compute()
    
    # Obtener historial para visualización
    history = fw.get_history()
    print(f"Algoritmo completado. Total de pasos registrados: {len(history)}")
    print()
    
    # Verificar ciclos negativos
    if fw.has_negative_cycle():
        print("⚠️  ADVERTENCIA: El grafo contiene un ciclo negativo!")
    else:
        print("✓ El grafo no contiene ciclos negativos.")
    print()
    
    # Mostrar matriz final
    print("Matriz final de distancias mínimas:")
    print("   ", "  ".join(f"{l:>6}" for l in labels))
    for i, row in enumerate(distances):
        row_str = "  ".join(f"{d:>6.1f}" if d != float('inf') else f"{'∞':>6}" 
                           for d in row)
        print(f"{labels[i]}  {row_str}")
    print()
    
    # Mostrar algunos caminos
    print("Ejemplos de caminos más cortos:")
    paths_to_show = [(0, 2), (0, 3), (1, 3)]
    for src, dst in paths_to_show:
        path = fw.get_path(src, dst)
        if path:
            path_labels = [labels[i] for i in path]
            dist = distances[src][dst]
            print(f"  {labels[src]} → {labels[dst]}: {' → '.join(path_labels)} "
                  f"(distancia: {dist:.1f})")
    print()
    
    # Iniciar visualización
    print("Iniciando visualización interactiva...")
    print("Controles:")
    print("  - Play: Inicia/reanuda la animación")
    print("  - Pause: Pausa la animación")
    print("  - Reset: Reinicia la animación al primer paso")
    print()
    print("La ventana mostrará:")
    print("  1. Matriz de distancias (izquierda)")
    print("  2. Panel de información del paso actual (derecha superior)")
    print("  3. Representación gráfica del grafo (derecha inferior)")
    print()
    
    visualizer = FloydWarshallVisualizer(num_vertices, labels)
    visualizer.visualize(history, save_gif=False)
    
    print("\n¡Demostración completada!")


def run_static_demo():
    """
    Ejecuta una demostración estática (sin animación) mostrando solo resultados finales.
    """
    print("=" * 60)
    print("DEMOSTRACIÓN ESTÁTICA - RESULTADOS FINALES")
    print("=" * 60)
    print()
    
    # Ejemplo 1
    print("EJEMPLO 1: Grafo con 4 vértices")
    print("-" * 40)
    num_v1, fw1, labels1 = create_example_graph_1()
    fw1.compute()
    
    visualizer1 = FloydWarshallVisualizer(num_v1, labels1)
    visualizer1.visualize_static(fw1.distances, "Ejemplo 1: Matriz Final de Distancias")
    
    # Ejemplo 2
    print("\nEJEMPLO 2: Grafo con 5 vértices (incluye pesos negativos)")
    print("-" * 40)
    num_v2, fw2, labels2 = create_example_graph_2()
    fw2.compute()
    
    visualizer2 = FloydWarshallVisualizer(num_v2, labels2)
    visualizer2.visualize_static(fw2.distances, "Ejemplo 2: Matriz Final de Distancias")


def main():
    """
    Función principal que maneja la ejecución del programa.
    """
    print("\n" + "=" * 60)
    print("ALGORITMO DE FLOYD-WARSHALL - VISUALIZACIÓN INTERACTIVA")
    print("=" * 60)
    print()
    print("Seleccione el modo de ejecución:")
    print("  1. Visualización Interactiva Completa (animación paso a paso)")
    print("  2. Visualización Estática (solo resultados finales)")
    print("  3. Salir")
    print()
    
    try:
        choice = input("Ingrese su opción (1-3): ").strip()
        
        if choice == '1':
            run_interactive_demo()
        elif choice == '2':
            run_static_demo()
        elif choice == '3':
            print("¡Hasta luego!")
            sys.exit(0)
        else:
            print("Opción no válida. Ejecutando modo interactivo por defecto...")
            run_interactive_demo()
    
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError durante la ejecución: {e}")
        print("Asegúrese de tener matplotlib instalado: pip install matplotlib")
        sys.exit(1)


if __name__ == "__main__":
    main()
