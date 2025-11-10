
from typing import List, Dict, Any


def sort_dict_list(dicts: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """Ordena una lista de diccionarios por la clave `key` usando una función lambda.
    
    Args:
        dicts: Lista de diccionarios a ordenar
        key: Nombre de la clave por la cual ordenar
        reverse: Si es True, ordena en orden descendente
    
    Returns:
        Nueva lista ordenada 
    """
    return sorted(dicts, key=lambda d: (0, d[key]) if key in d else (1, None), reverse=reverse)


def main():
    # Lista de diccionarios de ejemplo
    D = [
        {'make': 'Nokia', 'model': 216, 'color': 'Black'},
        {'make': 'Apple', 'model': 2, 'color': 'Silver'},
        {'make': 'Huawei', 'model': 50, 'color': 'Gold'},
        {'make': 'Samsung', 'model': 7, 'color': 'Blue'},
    ]
    
    print("=" * 60)
    print("ORDENAMIENTO DE LISTA DE DICCIONARIOS")
    print("=" * 60)
    
    # Mostrar lista original
    print("\n Lista original:")
    for i, item in enumerate(D, 1):
        print(f"  {i}. {item}")
    
    # Obtener las claves disponibles
    if D:
        available_keys = list(D[0].keys())
        print(f"\n Claves disponibles: {', '.join(available_keys)}")
    
    # Solicitar la clave por la cual ordenar
    print("\n" + "-" * 60)
    key_to_sort = input("Ingresa la key por la cual ordenar (ej: model, make, color): ").strip()
    
    # Verificar que la key existe
    if key_to_sort not in D[0]:
        print(f"\n Error: La key '{key_to_sort}' no existe en los diccionarios.")
        print(f"   Claves disponibles: {', '.join(available_keys)}")
        return
    
    # Preguntar orden (ascendente o descendente)
    order = input("¿Orden ascendente (a) o descendente (d)? [a]: ").strip().lower()
    reverse = (order == 'd')
    
    # Ordenar usando la función con lambda
    sorted_list = sort_dict_list(D, key_to_sort, reverse=reverse)
    
    # Mostrar resultado
    order_text = "descendente ↓" if reverse else "ascendente ↑"
    print(f"\n Lista ordenada por '{key_to_sort}' ({order_text}):")
    for i, item in enumerate(sorted_list, 1):
        print(f"  {i}. {item}")
    
    print("\n" + "=" * 60)
    print("Nota: La función usa una lambda → sorted(dicts, key=lambda d: d[key])")
    print("=" * 60)


if __name__ == '__main__':
    main()
