# 1 Averiguar el promedio

def average(nums: list[float]) -> float:
    """
    Recibe una lista de numeros y devuelve su primedio.
    """
    total = 0

    if nums != []:    # Si la lista no esta vacia, calculo la suma
      for n in nums:
        total = total + n

      average = total / len(nums)   #Averiguo el promedio

    else:
      average = 0   #Si la lista esta vacía el promedio es 0

    return average

assert average([]) == 0
assert average([5]) == 5
assert average([2, 4, 6]) == 4
assert average([-2, 2]) == 0

# 2 Averiguar la posición de los vecinos

def neighbour_positions(i: int, j: int) -> list[tuple[int, int]]:
    """
    Devuelve las posiciones de los vecinos (arriba, abajo, izquierda, derecha)
    más la posición (i, j) original.
    """
    # Cada elemento tiene 4 vecinos (si existen):
    # arriba (i-1, j), abajo (i+1, j), izquierda (i, j-1), derecha (i, j+1)
    # y él mismo.
    return [
        (i, j),        # él mismo
        (i-1, j),      # arriba
        (i+1, j),      # abajo
        (i, j-1),      # izquierda
        (i, j+1)       # derecha
    ]

assert neighbour_positions(2, 3) == [
    (2, 3),
    (1, 3),
    (3, 3),
    (2, 2),
    (2, 4)
]

assert neighbour_positions(0, 0) == [
    (0, 0),
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

# 3 Selección de posiciones válidas

def valid_positions(positions: list[tuple[int, int]], rows: int, cols: int):
    """
    Recibe posiciones candidatas y devuelve solo las que están dentro de la
    matriz.
    """
    selected = []
    # Recorro todas las posiciones candidatas
    for (i, j) in positions:
        # Solo acepto las posiciones que estén dentro del rango permitido
        if 0 <= i < rows and 0 <= j < cols:
            selected.append((i, j))

    return selected

rows = 3
cols = 4

# Metemos algunas posiciones válidas y otras NO válidas
positions = [
    (0, 0),   # válida
    (1, 2),   # válida
    (2, 3),   # válida (es la última válida)
    (-1, 0),  # fila negativa → inválida
    (3, 1),   # fila 3 no existe (máx 2) → inválida
    (1, 4)    # col 4 no existe (máx 3) → inválida
]

# Solo deben quedar las que están dentro de 0..rows-1 y 0..cols-1
assert valid_positions(positions, rows, cols) == [
    (0, 0),
    (1, 2),
    (2, 3)
]

# 4 Obtener valores reales a partir de posiciones

def values_positions(positions: list[tuple[int, int]], matrix: list[list[float]]):
    """
    Convierte posiciones (i, j) en valores reales de la matriz.
    """
    values = []
    # Recorro cada indice
    for (i, j) in positions:
        # Accedo al valor real que hay en esa casilla
        values.append(matrix[i][j])

    return values

matrix_ejemplo = [
    [1, 2, 3],   # fila 0
    [4, 5, 6]    # fila 1
]

# Cogemos algunas posiciones
pos = [(0, 0), (0, 2), (1, 1)]  # → deberían ser 1, 3, 5
assert values_positions(pos, matrix_ejemplo) == [1, 3, 5]

# 5 Funcion final

def average_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """
    Recibe una matriz de floats y devuelve una nueva matriz donde
    cada elemento es sustituido por el promedio del propio elemento
    y sus vecinos (comparten arista).
    """

    # Número de filas
    rows = len(matrix)
    # Número de columnas
    cols = len(matrix[0])

    # Aquí construiré la nueva matriz
    result = []

    # Recorro la matriz fila a fila
    for i in range(rows):

        # Construyo una fila nueva
        new_row = []

        for j in range(cols):

            # 1 Obtengo las posiciones de vecinos candidatos
            raw_neigh = neighbour_positions(i, j)

            # 2 Selecciono solo las posiciones válidas
            neigh = valid_positions(raw_neigh, rows, cols)

            # 3 Obtengo los valores reales de esos vecinos
            vals = values_positions(neigh, matrix)

            # 4 Calculo el promedio usando la función average
            avg = average(vals)

            # 5 Añado el promedio a la nueva fila
            new_row.append(avg)

        # Termino la fila y la meto en la matriz resultado
        result.append(new_row)

    return result

average_matrix([[1, 3],[5, 7]])

average_matrix([[2, 2],[2, 2]])

average_matrix([[10, 0],[0, 0]])