# Algoritmo de Floyd-Warshall - Visualización Interactiva

Proyecto completo que implementa el algoritmo de Floyd-Warshall con una visualización interactiva y dinámica que muestra paso a paso cómo funciona el algoritmo.

## 📋 Descripción

Este proyecto contiene una implementación completa del algoritmo de Floyd-Warshall para encontrar los caminos más cortos entre todos los pares de vértices en un grafo ponderado. Incluye:

- **Implementación modular** del algoritmo en Python
- **Visualización interactiva** con matplotlib que muestra la ejecución paso a paso
- **Animación** de la matriz de distancias y el grafo
- **Explicación detallada** de la lógica del algoritmo
- **Ejemplos predefinidos** para demostrar el funcionamiento

## 🎯 Características

- ✅ Visualización animada del algoritmo paso a paso
- ✅ Matriz de distancias coloreada dinámicamente
- ✅ Representación gráfica del grafo con aristas resaltadas
- ✅ Panel de información que explica cada iteración
- ✅ Controles interactivos (Play, Pause, Reset)
- ✅ Detección de ciclos negativos
- ✅ Reconstrucción de caminos más cortos
- ✅ Código completamente comentado y segmentado
- ✅ **Suite completo de pruebas unitarias** (31 tests)
  - Pruebas básicas de funcionalidad
  - Pruebas intermedias con grafos complejos
  - Pruebas avanzadas (pesos negativos, casos borde)
  - Pruebas de historial y visualización
  - Pruebas de rendimiento y escalabilidad
  - Pruebas de regresión
  - Pruebas de integración
  - Pruebas de casos extremos
- ✅ Cobertura de código verificada con pytest-cov

## 📁 Estructura del Proyecto

```
floyd_warshall/
├── algorithm.py              # Lógica principal del algoritmo
├── visualizer.py             # Módulo de visualización interactiva
├── main.py                   # Script de ejecución principal
├── test_floyd_warshall.py    # Suite completo de pruebas unitarias
├── EXPLICACION_ALGORITMO.md  # Documentación detallada del algoritmo
└── README.md                 # Este archivo
```

## 🚀 Instrucciones para Ejecutar en Linux

### Requisitos Previos

Asegúrate de tener instalado Python 3.6 o superior y las siguientes dependencias:

```bash
# Verificar versión de Python
python3 --version

# Instalar dependencias necesarias (si no están instaladas)
pip3 install matplotlib numpy
```

### Pasos para Ejecutar

1. **Navegar al directorio del proyecto:**

```bash
cd /workspace/floyd_warshall
```

2. **Ejecutar el programa principal:**

```bash
python3 main.py
```

3. **Seleccionar el modo de visualización:**

El programa mostrará un menú con las siguientes opciones:
   - **Opción 1**: Visualización Interactiva Completa (animación paso a paso con controles)
   - **Opción 2**: Visualización Estática (solo muestra resultados finales)
   - **Opción 3**: Salir del programa

4. **Ejecutar las pruebas unitarias (opcional pero recomendado):**

```bash
# Usando unittest (incluido en Python estándar)
python3 test_floyd_warshall.py

# O usando pytest (más características y mejor salida)
pip3 install pytest pytest-cov
python3 -m pytest test_floyd_warshall.py -v

# Con reporte de cobertura de código
python3 -m pytest test_floyd_warshall.py --cov=floyd_warshall --cov-report=term-missing
```

### Comandos Rápidos

```bash
# Ejecución directa sin menú interactivo (modo interactivo por defecto)
cd /workspace/floyd_warshall && python3 main.py
```

## 🎮 Controles de la Visualización Interactiva

Una vez que se abre la ventana de visualización:

| Botón | Función |
|-------|---------|
| **Play** | Inicia o reanuda la animación |
| **Pause** | Pausa la animación en el paso actual |
| **Reset** | Reinicia la animación al primer paso |

### Elementos de la Interfaz

La ventana de visualización contiene tres paneles principales:

1. **Matriz de Distancias (Izquierda)**
   - Muestra la matriz de distancias actualizada en cada paso
   - Las celdas se colorean según su estado:
     - 🟡 Amarillo: Celda actualizada en el paso actual
     - 🔴 Rojo claro: Fila del vértice origen (i)
     - 🔵 Azul claro: Columna del vértice destino (j)
     - 🟢 Verde claro: Filas/columnas relacionadas con el vértice intermediario (k)

2. **Panel de Información (Derecha Superior)**
   - Muestra detalles del paso actual
   - Indica qué vértices se están comparando
   - Muestra el cálculo realizado y el resultado

3. **Representación del Grafo (Derecha Inferior)**
   - Visualización gráfica del grafo
   - Nodos coloreados según su rol en la iteración actual
   - Aristas resaltadas según su participación en el cálculo

## 📊 Ejemplos Incluidos

### Ejemplo 1: Grafo con 4 Vértices

```
    Grafo:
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
    
    Aristas adicionales:
    D → A (peso: 2)
    D → B (peso: 6)
```

### Ejemplo 2: Grafo con 5 Vértices (incluye pesos negativos)

Grafo más complejo que demuestra el manejo de pesos negativos (sin ciclos negativos).

## 🔍 Explicación del Algoritmo

Para una explicación detallada del algoritmo, incluyendo:
- Fundamentos teóricos
- Pseudocódigo
- Complejidad computacional
- Ejemplo paso a paso
- Casos de uso
- Limitaciones

Consulta el archivo: **[EXPLICACION_ALGORITMO.md](./floyd_warshall/EXPLICACION_ALGORITMO.md)**

## 💻 Uso Programático

Puedes usar el algoritmo directamente en tu código:

```python
from floyd_warshall.algorithm import FloydWarshall

# Crear instancia con 4 vértices
fw = FloydWarshall(4)

# Agregar aristas (origen, destino, peso)
fw.add_edge(0, 1, 3)
fw.add_edge(0, 3, 5)
fw.add_edge(1, 2, 1)
fw.add_edge(2, 3, 4)

# Ejecutar el algoritmo
distances, predecessors = fw.compute()

# Obtener camino más corto
path = fw.get_path(0, 2)
print(f"Camino de 0 a 2: {path}")
print(f"Distancia: {distances[0][2]}")

# Verificar ciclos negativos
if fw.has_negative_cycle():
    print("El grafo tiene un ciclo negativo")
```

## 🛠️ Solución de Problemas

### Error: "No module named 'matplotlib'"

```bash
pip3 install matplotlib
```

### Error: "No module named 'numpy'"

```bash
pip3 install numpy
```

### La ventana no se muestra en sistemas sin interfaz gráfica

El programa requiere una interfaz gráfica (X11) para mostrar la visualización. En servidores headless, puedes:

1. Usar Xvfb (X Virtual Framebuffer):
```bash
sudo apt-get install xvfb
xvfb-run python3 main.py
```

2. O guardar la animación como GIF:
```python
visualizer.visualize(history, save_gif=True, gif_path='animacion.gif')
```

### Error de permisos en Linux

Si hay problemas de permisos:

```bash
chmod +x floyd_warshall/main.py
```

## 📝 Notas Importantes

- El algoritmo tiene complejidad O(n³), por lo que puede ser lento con grafos muy grandes (n > 100)
- La visualización es más clara con grafos pequeños (4-8 vértices)
- Los pesos negativos son soportados, pero los ciclos negativos causan resultados incorrectos
- La animación puede ajustarse modificando `self.speed` en la clase `FloydWarshallVisualizer`

## 👨‍💻 Autor

Proyecto educativo para la comprensión visual del algoritmo de Floyd-Warshall.

## 📚 Referencias

- Floyd, R. W. (1962). "Algorithm 97: Shortest Path"
- Cormen, T. H., et al. "Introduction to Algorithms", MIT Press
- [Documentación completa del algoritmo](./floyd_warshall/EXPLICACION_ALGORITMO.md)

---

**¡Disfruta explorando el algoritmo de Floyd-Warshall de manera interactiva!** 🎉
