"""
Módulo de visualización interactiva del algoritmo de Floyd-Warshall.
Utiliza matplotlib para crear una interfaz gráfica que muestra
paso a paso la ejecución del algoritmo.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.animation import FuncAnimation, PillowWriter
import numpy as np
from typing import List, Optional, Tuple
import math


class FloydWarshallVisualizer:
    """
    Clase para visualizar de manera interactiva y dinámica
    la ejecución del algoritmo de Floyd-Warshall.
    """
    
    def __init__(self, num_vertices: int, vertex_labels: Optional[List[str]] = None):
        """
        Inicializa el visualizador.
        
        Args:
            num_vertices: Número de vértices en el grafo.
            vertex_labels: Etiquetas opcionales para los vértices.
        """
        self.num_vertices = num_vertices
        self.vertex_labels = vertex_labels or [f"V{i}" for i in range(num_vertices)]
        self.fig = None
        self.ax_matrix = None
        self.ax_info = None
        self.ax_graph = None
        self.current_step = 0
        self.history = []
        self.is_playing = False
        self.animation = None
        self.speed = 500  # Velocidad de animación en ms
        
    def _get_node_positions(self) -> np.ndarray:
        """
        Calcula las posiciones de los nodos en un círculo.
        
        Returns:
            Array con las coordenadas (x, y) de cada nodo.
        """
        angles = np.linspace(0, 2 * np.pi, self.num_vertices, endpoint=False)
        positions = np.zeros((self.num_vertices, 2))
        positions[:, 0] = np.cos(angles)
        positions[:, 1] = np.sin(angles)
        return positions
    
    def setup_figure(self):
        """
        Configura la figura de matplotlib con todos los subplots necesarios.
        """
        self.fig = plt.figure(figsize=(16, 10))
        gs = self.fig.add_gridspec(2, 3, height_ratios=[1, 1])
        
        # Matriz de distancias (ocupa más espacio)
        self.ax_matrix = self.fig.add_subplot(gs[:, :2])
        
        # Panel de información
        self.ax_info = self.fig.add_subplot(gs[0, 2])
        
        # Grafo
        self.ax_graph = self.fig.add_subplot(gs[1, 2])
        
        self.fig.suptitle('Algoritmo de Floyd-Warshall - Visualización Interactiva', 
                         fontsize=16, fontweight='bold')
    
    def _draw_graph(self, distances: List[List[float]], 
                    highlight_k: Optional[int] = None,
                    highlight_i: Optional[int] = None,
                    highlight_j: Optional[int] = None):
        """
        Dibuja el grafo con las aristas coloreadas según su estado.
        
        Args:
            distances: Matriz de distancias actual.
            highlight_k: Vértice intermediario a resaltar.
            highlight_i: Vértice de origen a resaltar.
            highlight_j: Vértice de destino a resaltar.
        """
        self.ax_graph.clear()
        positions = self._get_node_positions()
        
        # Dibujar nodos
        for idx, pos in enumerate(positions):
            color = 'lightblue'
            if idx == highlight_k:
                color = 'yellow'  # Vértice intermediario
            elif idx == highlight_i or idx == highlight_j:
                color = 'lightcoral'  # Vértices siendo comparados
            
            circle = plt.Circle(pos, 0.1, color=color, ec='black', linewidth=2, zorder=3)
            self.ax_graph.add_patch(circle)
            
            # Etiqueta del nodo
            self.ax_graph.text(pos[0], pos[1] + 0.15, self.vertex_labels[idx],
                              ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        # Dibujar aristas
        for i in range(self.num_vertices):
            for j in range(self.num_vertices):
                if i != j and distances[i][j] != math.inf:
                    start = positions[i]
                    end = positions[j]
                    
                    # Determinar color de la arista
                    color = 'gray'
                    width = 1
                    if i == highlight_i and j == highlight_j:
                        color = 'red'
                        width = 3
                    elif i == highlight_k or j == highlight_k:
                        color = 'green'
                        width = 2
                    
                    # Calcular punto medio para la etiqueta
                    mid = (start + end) / 2
                    
                    # Dibujar línea
                    self.ax_graph.annotate('', xy=end, xytext=start,
                                          arrowprops=dict(arrowstyle='->',
                                                         color=color,
                                                         lw=width,
                                                         connectionstyle='arc3,rad=0.3'))
                    
                    # Etiqueta con el peso
                    weight_label = f"{distances[i][j]:.1f}" if distances[i][j] != math.inf else "∞"
                    self.ax_graph.text(mid[0], mid[1], weight_label,
                                      fontsize=8, ha='center', va='center',
                                      bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
        
        self.ax_graph.set_xlim(-1.5, 1.5)
        self.ax_graph.set_ylim(-1.5, 1.5)
        self.ax_graph.set_aspect('equal')
        self.ax_graph.axis('off')
        self.ax_graph.set_title('Grafo', fontsize=12, fontweight='bold')
    
    def _draw_matrix(self, distances: List[List[float]], 
                     highlight_k: Optional[int] = None,
                     highlight_i: Optional[int] = None,
                     highlight_j: Optional[int] = None,
                     updated_cell: Optional[Tuple[int, int]] = None):
        """
        Dibuja la matriz de distancias.
        
        Args:
            distances: Matriz de distancias actual.
            highlight_k: Vértice intermediario a resaltar.
            highlight_i: Vértice de origen a resaltar.
            highlight_j: Vértice de destino a resaltar.
            updated_cell: Celda que fue actualizada (fila, columna).
        """
        self.ax_matrix.clear()
        
        # Crear matriz para mostrar
        display_matrix = np.zeros((self.num_vertices, self.num_vertices))
        for i in range(self.num_vertices):
            for j in range(self.num_vertices):
                if distances[i][j] == math.inf:
                    display_matrix[i, j] = np.nan
                else:
                    display_matrix[i, j] = distances[i][j]
        
        # Crear mapa de colores
        im = self.ax_matrix.imshow(display_matrix, cmap='RdYlGn_r', 
                                   vmin=0, vmax=np.nanmax(display_matrix) if not np.all(np.isnan(display_matrix)) else 1)
        
        # Mostrar valores en las celdas
        for i in range(self.num_vertices):
            for j in range(self.num_vertices):
                if distances[i][j] == math.inf:
                    text = '∞'
                else:
                    text = f'{distances[i][j]:.1f}'
                
                # Determinar color de fondo de la celda
                facecolor = 'white'
                if updated_cell and i == updated_cell[0] and j == updated_cell[1]:
                    facecolor = 'yellow'
                elif highlight_i is not None and i == highlight_i:
                    facecolor = 'lightcoral'
                elif highlight_j is not None and j == highlight_j:
                    facecolor = 'lightblue'
                elif highlight_k is not None and (i == highlight_k or j == highlight_k):
                    facecolor = 'lightgreen'
                
                self.ax_matrix.text(j, i, text, ha='center', va='center',
                                   fontsize=9, fontweight='bold',
                                   bbox=dict(boxstyle='round', facecolor=facecolor, alpha=0.7, edgecolor='black'))
        
        # Configurar etiquetas
        self.ax_matrix.set_xticks(range(self.num_vertices))
        self.ax_matrix.set_yticks(range(self.num_vertices))
        self.ax_matrix.set_xticklabels(self.vertex_labels)
        self.ax_matrix.set_yticklabels(self.vertex_labels)
        
        self.ax_matrix.set_xlabel('Destino (j)', fontsize=11, fontweight='bold')
        self.ax_matrix.set_ylabel('Origen (i)', fontsize=11, fontweight='bold')
        self.ax_matrix.set_title('Matriz de Distancias', fontsize=12, fontweight='bold')
        
        # Agregar barra de colores
        cbar = self.fig.colorbar(im, ax=self.ax_matrix, shrink=0.8)
        cbar.set_label('Distancia', fontsize=10)
    
    def _update_info_panel(self, step_data: dict, step_number: int, total_steps: int):
        """
        Actualiza el panel de información con detalles del paso actual.
        
        Args:
            step_data: Datos del paso actual.
            step_number: Número del paso actual.
            total_steps: Total de pasos en la animación.
        """
        self.ax_info.clear()
        self.ax_info.axis('off')
        
        k = step_data['k']
        i = step_data['i']
        j = step_data['j']
        old_dist = step_data['old_dist']
        new_dist = step_data['new_dist']
        updated = step_data['updated']
        
        info_text = f"""
        ════════════════════════════════════
        PASO {step_number} de {total_steps}
        ════════════════════════════════════
        
        Iteración Principal: k = {k} ({self.vertex_labels[k]})
        
        Comparando:
        • Origen: i = {i} ({self.vertex_labels[i]})
        • Destino: j = {j} ({self.vertex_labels[j]})
        
        Cálculo:
        d[{i}][{j}] = min(
            d[{i}][{j}] = {old_dist if old_dist != float('inf') else '∞'},
            d[{i}][{k}] + d[{k}][{j}]
        )
        
        Resultado:
        {'✓ ACTUALIZADO' if updated else '✗ Sin cambio'}
        
        Nueva distancia: {new_dist if new_dist != float('inf') else '∞'}
        ════════════════════════════════════
        """
        
        self.ax_info.text(0.1, 0.5, info_text, fontsize=10, family='monospace',
                         verticalalignment='center', transform=self.ax_info.transAxes,
                         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    def animate_step(self, frame: int):
        """
        Función llamada en cada frame de la animación.
        
        Args:
            frame: Número del frame actual.
        """
        if frame >= len(self.history):
            return
        
        step_data = self.history[frame]
        
        # Limpiar celdas actualizadas
        updated_cell = (step_data['i'], step_data['j']) if step_data['updated'] else None
        
        # Dibujar matriz
        self._draw_matrix(step_data['distances_snapshot'],
                         highlight_k=step_data['k'],
                         highlight_i=step_data['i'],
                         highlight_j=step_data['j'],
                         updated_cell=updated_cell)
        
        # Dibujar grafo
        self._draw_graph(step_data['distances_snapshot'],
                        highlight_k=step_data['k'],
                        highlight_i=step_data['i'],
                        highlight_j=step_data['j'])
        
        # Actualizar panel de información
        self._update_info_panel(step_data, frame + 1, len(self.history))
        
        self.fig.canvas.draw_idle()
    
    def visualize(self, history: List[dict], save_gif: bool = False, gif_path: str = 'floyd_warshall.gif'):
        """
        Inicia la visualización animada del algoritmo.
        
        Args:
            history: Historial de pasos del algoritmo.
            save_gif: Si es True, guarda la animación como GIF.
            gif_path: Ruta donde guardar el GIF.
        """
        self.history = history
        
        if not history:
            print("No hay historial para visualizar.")
            return
        
        self.setup_figure()
        
        # Crear animación
        self.animation = FuncAnimation(
            self.fig,
            self.animate_step,
            frames=len(history),
            interval=self.speed,
            blit=False,
            repeat=True
        )
        
        # Agregar botones de control
        ax_play = plt.axes([0.7, 0.02, 0.1, 0.04])
        ax_pause = plt.axes([0.81, 0.02, 0.1, 0.04])
        ax_reset = plt.axes([0.92, 0.02, 0.07, 0.04])
        
        btn_play = plt.Button(ax_play, 'Play')
        btn_pause = plt.Button(ax_pause, 'Pause')
        btn_reset = plt.Button(ax_reset, 'Reset')
        
        def on_play(event):
            self.animation.event_source.start()
        
        def on_pause(event):
            self.animation.event_source.stop()
        
        def on_reset(event):
            self.animation.frame_seq = self.animation.new_frame_seq()
            self.animate_step(0)
            self.animation.event_source.stop()
        
        btn_play.on_clicked(on_play)
        btn_pause.on_clicked(on_pause)
        btn_reset.on_clicked(on_reset)
        
        plt.tight_layout(rect=[0, 0.05, 1, 0.95])
        
        if save_gif:
            print(f"Guardando animación como {gif_path}...")
            writer = PillowWriter(fps=2)
            self.animation.save(gif_path, writer=writer)
            print(f"Animación guardada exitosamente en {gif_path}")
        
        plt.show()
    
    def visualize_static(self, distances: List[List[float]], title: str = "Matriz Final de Distancias"):
        """
        Muestra una visualización estática de la matriz final.
        
        Args:
            distances: Matriz de distancias final.
            title: Título de la figura.
        """
        fig, ax = plt.subplots(figsize=(10, 8))
        
        display_matrix = np.zeros((self.num_vertices, self.num_vertices))
        for i in range(self.num_vertices):
            for j in range(self.num_vertices):
                if distances[i][j] == math.inf:
                    display_matrix[i, j] = np.nan
                else:
                    display_matrix[i, j] = distances[i][j]
        
        im = ax.imshow(display_matrix, cmap='RdYlGn_r', 
                      vmin=0, vmax=np.nanmax(display_matrix) if not np.all(np.isnan(display_matrix)) else 1)
        
        for i in range(self.num_vertices):
            for j in range(self.num_vertices):
                if distances[i][j] == math.inf:
                    text = '∞'
                else:
                    text = f'{distances[i][j]:.1f}'
                
                ax.text(j, i, text, ha='center', va='center',
                       fontsize=12, fontweight='bold',
                       bbox=dict(boxstyle='round', facecolor='white', alpha=0.8, edgecolor='black'))
        
        ax.set_xticks(range(self.num_vertices))
        ax.set_yticks(range(self.num_vertices))
        ax.set_xticklabels(self.vertex_labels)
        ax.set_yticklabels(self.vertex_labels)
        
        ax.set_xlabel('Destino (j)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Origen (i)', fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold')
        
        cbar = fig.colorbar(im, ax=ax)
        cbar.set_label('Distancia', fontsize=11)
        
        plt.tight_layout()
        plt.show()
