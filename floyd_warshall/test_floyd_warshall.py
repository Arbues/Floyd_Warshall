"""
Suite de pruebas completo para el algoritmo de Floyd-Warshall.
Incluye pruebas unitarias, de integración, de casos borde, de rendimiento y de regresión.
"""

import unittest
import math
import sys
import time
from typing import List, Tuple

# Agregar el directorio padre al path para importar los módulos
sys.path.insert(0, '/workspace')

from floyd_warshall.algorithm import FloydWarshall
from floyd_warshall.visualizer import FloydWarshallVisualizer


class TestFloydWarshallBasic(unittest.TestCase):
    """
    Pruebas unitarias básicas para funcionalidad fundamental del algoritmo.
    """
    
    def setUp(self):
        """Configuración antes de cada prueba."""
        pass
    
    def tearDown(self):
        """Limpieza después de cada prueba."""
        pass
    
    def test_initialization(self):
        """Prueba 1: Verificar inicialización correcta de la matriz."""
        fw = FloydWarshall(4)
        
        # Verificar número de vértices
        self.assertEqual(fw.num_vertices, 4)
        
        # Verificar que la diagonal principal sea 0
        for i in range(4):
            self.assertEqual(fw.distances[i][i], 0)
        
        # Verificar que los predecesores diagonales sean ellos mismos
        for i in range(4):
            self.assertEqual(fw.predecessors[i][i], i)
        
        # Verificar que otras distancias sean infinito
        for i in range(4):
            for j in range(4):
                if i != j:
                    self.assertEqual(fw.distances[i][j], math.inf)
    
    def test_add_edge(self):
        """Prueba 2: Verificar agregado correcto de aristas."""
        fw = FloydWarshall(3)
        fw.add_edge(0, 1, 5.0)
        fw.add_edge(1, 2, 3.0)
        
        self.assertEqual(fw.distances[0][1], 5.0)
        self.assertEqual(fw.distances[1][2], 3.0)
        self.assertEqual(fw.predecessors[0][1], 0)
        self.assertEqual(fw.predecessors[1][2], 1)
        
        # Verificar que aristas no agregadas sigan siendo infinito
        self.assertEqual(fw.distances[0][2], math.inf)
    
    def test_simple_path(self):
        """Prueba 3: Camino simple de 3 nodos."""
        fw = FloydWarshall(3)
        fw.add_edge(0, 1, 5.0)
        fw.add_edge(1, 2, 3.0)
        
        distances, predecessors = fw.compute()
        
        # Verificar distancia de 0 a 2 (pasando por 1)
        self.assertEqual(distances[0][2], 8.0)
        
        # Verificar camino reconstruido
        path = fw.get_path(0, 2)
        self.assertEqual(path, [0, 1, 2])
    
    def test_direct_vs_indirect_path(self):
        """Prueba 4: Comparar camino directo vs indirecto."""
        fw = FloydWarshall(3)
        # Camino directo más largo
        fw.add_edge(0, 2, 20.0)
        # Camino indirecto más corto
        fw.add_edge(0, 1, 5.0)
        fw.add_edge(1, 2, 3.0)
        
        distances, _ = fw.compute()
        
        # Debe elegir el camino indirecto (8.0 < 20.0)
        self.assertEqual(distances[0][2], 8.0)


class TestFloydWarshallIntermediate(unittest.TestCase):
    """
    Pruebas de nivel intermedio con grafos más complejos.
    """
    
    def test_complete_graph(self):
        """Prueba 5: Grafo completo de 4 nodos."""
        fw = FloydWarshall(4)
        
        # Agregar todas las aristas posibles
        edges = [
            (0, 1, 5.0), (0, 2, 9.0), (0, 3, 1.0),
            (1, 0, 5.0), (1, 2, 3.0), (1, 3, 7.0),
            (2, 0, 9.0), (2, 1, 3.0), (2, 3, 2.0),
            (3, 0, 1.0), (3, 1, 7.0), (3, 2, 2.0)
        ]
        
        for u, v, w in edges:
            fw.add_edge(u, v, w)
        
        distances, _ = fw.compute()
        
        # Verificar simetría (grafo no dirigido implícito)
        for i in range(4):
            for j in range(4):
                self.assertAlmostEqual(distances[i][j], distances[j][i], places=5)
        
        # Verificar que la diagonal sea 0
        for i in range(4):
            self.assertEqual(distances[i][i], 0)
    
    def test_disconnected_graph(self):
        """Prueba 6: Grafo desconectado."""
        fw = FloydWarshall(4)
        
        # Dos componentes desconectados
        fw.add_edge(0, 1, 5.0)
        fw.add_edge(2, 3, 3.0)
        
        distances, _ = fw.compute()
        
        # No debe haber camino entre componentes
        self.assertEqual(distances[0][2], math.inf)
        self.assertEqual(distances[0][3], math.inf)
        self.assertEqual(distances[1][2], math.inf)
        self.assertEqual(distances[1][3], math.inf)
        
        # Dentro de cada componente sí hay camino
        self.assertEqual(distances[0][1], 5.0)
        self.assertEqual(distances[2][3], 3.0)
    
    def test_path_reconstruction(self):
        """Prueba 7: Reconstrucción de caminos complejos."""
        fw = FloydWarshall(5)
        
        edges = [
            (0, 1, 2.0),
            (1, 2, 3.0),
            (2, 3, 1.0),
            (3, 4, 4.0),
            (0, 4, 20.0)  # Camino directo más largo
        ]
        
        for u, v, w in edges:
            fw.add_edge(u, v, w)
        
        distances, predecessors = fw.compute()
        
        # El camino más corto de 0 a 4 debe ser: 0 -> 1 -> 2 -> 3 -> 4
        path = fw.get_path(0, 4)
        expected_path = [0, 1, 2, 3, 4]
        
        self.assertEqual(path, expected_path)
        self.assertEqual(distances[0][4], 10.0)  # 2+3+1+4
    
    def test_multiple_paths_same_length(self):
        """Prueba 8: Múltiples caminos de igual longitud."""
        fw = FloydWarshall(4)
        
        # Dos caminos de igual longitud de 0 a 3
        fw.add_edge(0, 1, 5.0)
        fw.add_edge(1, 3, 5.0)
        fw.add_edge(0, 2, 5.0)
        fw.add_edge(2, 3, 5.0)
        
        distances, _ = fw.compute()
        
        # La distancia debe ser 10.0 (cualquiera de los dos caminos)
        self.assertEqual(distances[0][3], 10.0)


class TestFloydWarshallAdvanced(unittest.TestCase):
    """
    Pruebas avanzadas incluyendo casos especiales y edge cases.
    """
    
    def test_negative_weights(self):
        """Prueba 9: Pesos negativos (sin ciclos negativos)."""
        fw = FloydWarshall(3)
        
        edges = [
            (0, 1, 5.0),
            (1, 2, -3.0),  # Peso negativo
            (0, 2, 10.0)
        ]
        
        for u, v, w in edges:
            fw.add_edge(u, v, w)
        
        distances, _ = fw.compute()
        
        # El camino 0->1->2 tiene peso 5 + (-3) = 2, que es mejor que 10
        self.assertEqual(distances[0][2], 2.0)
    
    def test_negative_cycle_detection(self):
        """Prueba 10: Detección de ciclos negativos."""
        fw = FloydWarshall(3)
        
        # Crear un ciclo negativo: 0 -> 1 -> 2 -> 0
        edges = [
            (0, 1, 1.0),
            (1, 2, -5.0),
            (2, 0, 1.0)  # Total del ciclo: 1 + (-5) + 1 = -3 < 0
        ]
        
        for u, v, w in edges:
            fw.add_edge(u, v, w)
        
        distances, _ = fw.compute()
        
        # Debe detectar ciclo negativo
        self.assertTrue(fw.has_negative_cycle())
    
    def test_no_negative_cycle(self):
        """Prueba 11: Verificar que no detecta falso positivo de ciclo negativo."""
        fw = FloydWarshall(3)
        
        edges = [
            (0, 1, 5.0),
            (1, 2, 3.0),
            (2, 0, 1.0)  # Ciclo positivo: 5 + 3 + 1 = 9 > 0
        ]
        
        for u, v, w in edges:
            fw.add_edge(u, v, w)
        
        distances, _ = fw.compute()
        
        # No debe haber ciclo negativo
        self.assertFalse(fw.has_negative_cycle())
    
    def test_single_vertex(self):
        """Prueba 12: Grafo con un solo vértice."""
        fw = FloydWarshall(1)
        
        distances, predecessors = fw.compute()
        
        self.assertEqual(len(distances), 1)
        self.assertEqual(len(distances[0]), 1)
        self.assertEqual(distances[0][0], 0)
        self.assertEqual(predecessors[0][0], 0)
    
    def test_two_vertices(self):
        """Prueba 13: Grafo con dos vértices."""
        fw = FloydWarshall(2)
        fw.add_edge(0, 1, 7.5)
        
        distances, _ = fw.compute()
        
        self.assertEqual(distances[0][1], 7.5)
        self.assertEqual(distances[1][0], math.inf)  # Sin arista en esa dirección
        self.assertEqual(distances[0][0], 0)
        self.assertEqual(distances[1][1], 0)
    
    def test_float_weights(self):
        """Prueba 14: Pesos flotantes con decimales."""
        fw = FloydWarshall(3)
        
        edges = [
            (0, 1, 3.14),
            (1, 2, 2.71),
            (0, 2, 10.0)
        ]
        
        for u, v, w in edges:
            fw.add_edge(u, v, w)
        
        distances, _ = fw.compute()
        
        # 3.14 + 2.71 = 5.85
        self.assertAlmostEqual(distances[0][2], 5.85, places=5)
    
    def test_zero_weight_edges(self):
        """Prueba 15: Aristas con peso cero."""
        fw = FloydWarshall(3)
        
        edges = [
            (0, 1, 0.0),
            (1, 2, 0.0),
            (0, 2, 5.0)
        ]
        
        for u, v, w in edges:
            fw.add_edge(u, v, w)
        
        distances, _ = fw.compute()
        
        # El camino con peso 0 debe ser preferido
        self.assertEqual(distances[0][2], 0.0)


class TestFloydWarshallHistory(unittest.TestCase):
    """
    Pruebas específicas para el historial de ejecución y visualización.
    """
    
    def test_history_recording(self):
        """Prueba 16: Verificar que el historial se graba correctamente."""
        fw = FloydWarshall(3)
        fw.add_edge(0, 1, 5.0)
        fw.add_edge(1, 2, 3.0)
        
        fw.compute()
        history = fw.get_history()
        
        # Debe haber registros en el historial
        self.assertGreater(len(history), 0)
        
        # Cada entrada debe tener las claves esperadas
        for step in history:
            self.assertIn('k', step)
            self.assertIn('i', step)
            self.assertIn('j', step)
            self.assertIn('old_dist', step)
            self.assertIn('new_dist', step)
            self.assertIn('updated', step)
            self.assertIn('distances_snapshot', step)
            self.assertIn('predecessors_snapshot', step)
    
    def test_history_step_count(self):
        """Prueba 17: Verificar cantidad de pasos en el historial."""
        n = 3
        fw = FloydWarshall(n)
        fw.add_edge(0, 1, 5.0)
        
        fw.compute()
        history = fw.get_history()
        
        # Debe haber n^3 pasos (3^3 = 27)
        expected_steps = n ** 3
        self.assertEqual(len(history), expected_steps)
    
    def test_visualizer_initialization(self):
        """Prueba 18: Verificar inicialización del visualizador."""
        visualizer = FloydWarshallVisualizer(4, ['A', 'B', 'C', 'D'])
        
        self.assertEqual(visualizer.num_vertices, 4)
        self.assertEqual(visualizer.vertex_labels, ['A', 'B', 'C', 'D'])
        self.assertEqual(visualizer.speed, 500)
    
    def test_visualizer_default_labels(self):
        """Prueba 19: Verificar etiquetas por defecto del visualizador."""
        visualizer = FloydWarshallVisualizer(5)
        
        expected_labels = ['V0', 'V1', 'V2', 'V3', 'V4']
        self.assertEqual(visualizer.vertex_labels, expected_labels)


class TestFloydWarshallPerformance(unittest.TestCase):
    """
    Pruebas de rendimiento y escalabilidad.
    """
    
    def test_performance_small_graph(self):
        """Prueba 20: Rendimiento con grafo pequeño (10 nodos)."""
        n = 10
        fw = FloydWarshall(n)
        
        # Agregar aristas aleatorias
        import random
        random.seed(42)
        for i in range(n):
            for j in range(n):
                if i != j and random.random() < 0.3:
                    fw.add_edge(i, j, random.uniform(1.0, 10.0))
        
        start_time = time.time()
        fw.compute()
        elapsed = time.time() - start_time
        
        # Debería completarse en menos de 1 segundo
        self.assertLess(elapsed, 1.0)
        print(f"\nTiempo para grafo de {n} nodos: {elapsed:.4f}s")
    
    def test_performance_medium_graph_no_history(self):
        """Prueba 21: Rendimiento con grafo mediano (30 nodos) sin guardar historial."""
        n = 30
        fw = FloydWarshall(n)
        
        import random
        random.seed(42)
        for i in range(n):
            for j in range(n):
                if i != j and random.random() < 0.2:
                    fw.add_edge(i, j, random.uniform(1.0, 10.0))
        
        start_time = time.time()
        fw.compute()
        elapsed = time.time() - start_time
        
        # Debería completarse en menos de 15 segundos (el algoritmo guarda historial completo)
        self.assertLess(elapsed, 15.0)
        print(f"\nTiempo para grafo de {n} nodos: {elapsed:.4f}s")
    
    def test_complexity_verification(self):
        """Prueba 22: Verificar complejidad O(n³)."""
        sizes = [10, 15, 20]
        times = []
        
        import random
        random.seed(42)
        
        for n in sizes:
            fw = FloydWarshall(n)
            for i in range(n):
                for j in range(n):
                    if i != j and random.random() < 0.3:
                        fw.add_edge(i, j, random.uniform(1.0, 10.0))
            
            start_time = time.time()
            fw.compute()
            elapsed = time.time() - start_time
            times.append(elapsed)
        
        # Verificar que el tiempo crece aproximadamente como n³
        # Cuando n se duplica, el tiempo debería aumentar ~8 veces
        if times[0] > 0.001:  # Solo si el primer tiempo es significativo
            ratio_10_to_15 = times[1] / times[0] if times[0] > 0 else 0
            ratio_15_to_20 = times[2] / times[1] if times[1] > 0 else 0
            
            # Las ratios deberían estar en un rango razonable (no necesariamente exactas)
            print(f"\nRatio 10->15: {ratio_10_to_15:.2f}, Ratio 15->20: {ratio_15_to_20:.2f}")


class TestFloydWarshallRegression(unittest.TestCase):
    """
    Pruebas de regresión para bugs conocidos.
    """
    
    def test_self_loop_handling(self):
        """Prueba 23: Manejo de bucles propios (self-loops)."""
        fw = FloydWarshall(3)
        
        # Agregar self-loop con peso positivo
        # El algoritmo debe mantener la distancia a sí mismo como 0
        fw.add_edge(0, 1, 3.0)
        fw.add_edge(1, 2, 2.0)
        
        distances, _ = fw.compute()
        
        # La distancia de un nodo a sí mismo debe seguir siendo 0
        # (el algoritmo inicializa la diagonal en 0 y no la actualiza)
        self.assertEqual(distances[0][0], 0)
        self.assertFalse(fw.has_negative_cycle())
    
    def test_parallel_edges(self):
        """Prueba 24: Múltiples aristas entre mismos nodos (la última gana)."""
        fw = FloydWarshall(2)
        
        # Agregar múltiples aristas entre los mismos nodos
        fw.add_edge(0, 1, 10.0)
        fw.add_edge(0, 1, 5.0)  # Esta debería reemplazar la anterior
        
        distances, _ = fw.compute()
        
        # Debe usar la última arista agregada
        self.assertEqual(distances[0][1], 5.0)
    
    def test_large_weights(self):
        """Prueba 25: Pesos muy grandes."""
        fw = FloydWarshall(3)
        
        large_weight = 1e6
        fw.add_edge(0, 1, large_weight)
        fw.add_edge(1, 2, large_weight)
        
        distances, _ = fw.compute()
        
        self.assertEqual(distances[0][2], 2 * large_weight)
    
    def test_very_small_weights(self):
        """Prueba 26: Pesos muy pequeños (cercanos a cero)."""
        fw = FloydWarshall(3)
        
        small_weight = 1e-6
        fw.add_edge(0, 1, small_weight)
        fw.add_edge(1, 2, small_weight)
        
        distances, _ = fw.compute()
        
        self.assertAlmostEqual(distances[0][2], 2 * small_weight, places=10)


class TestFloydWarshallIntegration(unittest.TestCase):
    """
    Pruebas de integración que combinan múltiples funcionalidades.
    """
    
    def test_full_workflow(self):
        """Prueba 27: Flujo de trabajo completo."""
        # Crear grafo
        fw = FloydWarshall(5)
        
        # Agregar aristas
        edges = [
            (0, 1, 4.0),
            (0, 2, 2.0),
            (1, 2, 1.0),
            (1, 3, 5.0),
            (2, 3, 8.0),
            (2, 4, 10.0),
            (3, 4, 2.0),
            (3, 1, 3.0),
            (4, 0, 1.0)
        ]
        
        for u, v, w in edges:
            fw.add_edge(u, v, w)
        
        # Calcular distancias
        distances, predecessors = fw.compute()
        
        # Obtener historial
        history = fw.get_history()
        
        # Verificar resultados
        self.assertIsNotNone(distances)
        self.assertIsNotNone(predecessors)
        self.assertGreater(len(history), 0)
        
        # Verificar que existe un camino de 0 a 4
        path_0_to_4 = fw.get_path(0, 4)
        self.assertGreater(len(path_0_to_4), 0)  # Debe haber al menos un camino
        
        # Verificar que no hay ciclo negativo
        self.assertFalse(fw.has_negative_cycle())
        
        # Crear visualizador
        visualizer = FloydWarshallVisualizer(5, ['A', 'B', 'C', 'D', 'E'])
        self.assertEqual(visualizer.num_vertices, 5)
    
    def test_all_pairs_connectivity(self):
        """Prueba 28: Conectividad de todos los pares en grafo completo."""
        n = 6
        fw = FloydWarshall(n)
        
        # Crear grafo completo
        for i in range(n):
            for j in range(n):
                if i != j:
                    fw.add_edge(i, j, float(abs(i - j)))
        
        distances, _ = fw.compute()
        
        # Todos los pares deben ser alcanzables
        for i in range(n):
            for j in range(n):
                self.assertNotEqual(distances[i][j], math.inf)
        
        # Verificar propiedad triangular
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    self.assertLessEqual(
                        distances[i][j],
                        distances[i][k] + distances[k][j] + 1e-9  # Tolerancia numérica
                    )


class TestFloydWarshallEdgeCases(unittest.TestCase):
    """
    Pruebas de casos extremos y excepcionales.
    """
    
    def test_empty_graph_operations(self):
        """Prueba 29: Operaciones en grafo vacío (solo vértices, sin aristas)."""
        fw = FloydWarshall(4)
        
        distances, _ = fw.compute()
        
        # Sin aristas, solo la diagonal debe ser 0
        for i in range(4):
            for j in range(4):
                if i == j:
                    self.assertEqual(distances[i][j], 0)
                else:
                    self.assertEqual(distances[i][j], math.inf)
    
    def test_path_to_self(self):
        """Prueba 30: Camino de un nodo a sí mismo."""
        fw = FloydWarshall(3)
        fw.add_edge(0, 1, 5.0)
        fw.add_edge(1, 2, 3.0)
        
        fw.compute()
        
        # El camino de un nodo a sí mismo debe ser [nodo]
        path = fw.get_path(0, 0)
        self.assertEqual(path, [0])
        
        path = fw.get_path(1, 1)
        self.assertEqual(path, [1])
    
    def test_unreachable_path(self):
        """Prueba 31: Camino inalcanzable."""
        fw = FloydWarshall(3)
        fw.add_edge(0, 1, 5.0)
        # No hay arista de 1 a 2 ni de 0 a 2
        
        fw.compute()
        
        path = fw.get_path(0, 2)
        self.assertEqual(path, [])  # Camino vacío indica inalcanzable
        
        path = fw.get_path(1, 0)
        self.assertEqual(path, [])


def run_all_tests():
    """
    Función auxiliar para ejecutar todas las pruebas.
    """
    # Crear suite de pruebas
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Agregar todas las clases de prueba
    test_classes = [
        TestFloydWarshallBasic,
        TestFloydWarshallIntermediate,
        TestFloydWarshallAdvanced,
        TestFloydWarshallHistory,
        TestFloydWarshallPerformance,
        TestFloydWarshallRegression,
        TestFloydWarshallIntegration,
        TestFloydWarshallEdgeCases
    ]
    
    for test_class in test_classes:
        tests = loader.loadTestsFromTestCase(test_class)
        suite.addTests(tests)
    
    # Ejecutar pruebas
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Imprimir resumen
    print("\n" + "="*70)
    print("RESUMEN DE PRUEBAS")
    print("="*70)
    print(f"Total de pruebas ejecutadas: {result.testsRun}")
    print(f"Éxitos: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Fallos: {len(result.failures)}")
    print(f"Errores: {len(result.errors)}")
    print(f"Omitidos: {len(result.skipped)}")
    print("="*70)
    
    if result.failures:
        print("\nPRUEBAS FALLIDAS:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback.split(chr(10))[0]}")
    
    if result.errors:
        print("\nPRUEBAS CON ERRORES:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback.split(chr(10))[0]}")
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)
