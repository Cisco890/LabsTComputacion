
from typing import List


def transpose_matrix(matrix: List[List[int]]) -> List[List[int]]:
    """Calcula la matriz transpuesta usando lambda.
    
    La transpuesta convierte filas en columnas y columnas en filas.
    Se usa lambda con map y zip para realizar la operación.
    
    Args:
        matrix: Matriz representada como lista de listas
    
    Returns:
        Matriz transpuesta como lista de listas
    """
    # Usamos zip(*matrix) para transponer y lambda para convertir cada tupla en lista
    return list(map(lambda row: list(row), zip(*matrix)))


def print_matrix(matrix: List[List[int]], name: str = "Matriz"):
    """Imprime una matriz de forma legible."""
    print(f"\n{name}:")
    for row in matrix:
        print(f"  {row}")


def parse_matrix_input() -> List[List[int]]:
    """Permite al usuario ingresar una matriz."""
    print("\nIngresa la matriz fila por fila.")
    print("Para cada fila, ingresa los números separados por espacios.")
    print("Escribe 'fin' cuando termines de ingresar filas.\n")
    
    matrix = []
    row_num = 1
    
    while True:
        user_input = input(f"Fila {row_num} (o 'fin' para terminar): ").strip()
        
        if user_input.lower() == 'fin':
            break
        
        try:
            # Convertir la entrada en lista de enteros
            row = list(map(int, user_input.split()))
            if row:  # Solo agregar si la fila no está vacía
                matrix.append(row)
                row_num += 1
        except ValueError:
            print(" Error: Ingresa solo números separados por espacios.")
    
    return matrix


def main():
    print("=" * 60)
    print("CÁLCULO DE MATRIZ TRANSPUESTA CON LAMBDA")
    print("=" * 60)
    
    # Matriz de ejemplo del ejercicio
    example_matrix = [
        [1, 2, 3, 1],
        [4, 5, 6, 0],
        [7, 8, 9, -11]
    ]
    
    print("\n¿Qué deseas hacer?")
    print("1. Usar matriz de ejemplo del ejercicio")
    print("2. Ingresar tu propia matriz")
    
    choice = input("\nElige una opción (1 o 2): ").strip()
    
    if choice == "2":
        # Usuario ingresa su matriz
        X = parse_matrix_input()
        if not X:
            print("\n No se ingresó ninguna matriz. Usando matriz de ejemplo.")
            X = example_matrix
    else:
        # Usar matriz de ejemplo
        X = example_matrix
    
    # Mostrar matriz original
    print("\n" + "-" * 60)
    print_matrix(X, "X (Matriz original)")
    print(f"Dimensiones: {len(X)} filas × {len(X[0]) if X else 0} columnas")
    
    # Calcular transpuesta usando lambda
    Y = transpose_matrix(X)
    
    # Mostrar matriz transpuesta
    print_matrix(Y, "Y = X^T (Matriz transpuesta)")
    print(f"Dimensiones: {len(Y)} filas × {len(Y[0]) if Y else 0} columnas")
    



if __name__ == '__main__':
    main()
