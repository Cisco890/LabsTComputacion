
from typing import List, Any


def remove_elements(original_list: List[Any], elements_to_remove: List[Any]) -> List[Any]:
    """Elimina elementos de una lista usando lambda y filter.
    
    Args:
        original_list: Lista original de elementos
        elements_to_remove: Lista de elementos a eliminar
    
    Returns:
        Nueva lista con los elementos remanentes (que no están en elements_to_remove)
    """
    # Usamos filter con lambda para mantener solo los elementos que NO están en la lista de eliminación
    return list(filter(lambda x: x not in elements_to_remove, original_list))


def main():
    print("=" * 70)
    print("ELIMINACIÓN DE ELEMENTOS DE UNA LISTA CON LAMBDA")
    print("=" * 70)
    
    # Lista original fija
    original = ['rojo', 'verde', 'azul', 'amarillo', 'gris', 'blanco', 'negro']
    
    print(f"\n Lista original:")
    print(f"   {original}")
    
    # Usuario ingresa los elementos a borrar
    print("\n" + "-" * 70)
    print("Ingresa los elementos a borrar separados por comas:")
    print("(Ejemplo: amarillo, café, blanco)")
    
    user_input = input("\nElementos a borrar: ").strip()
    to_remove = [x.strip() for x in user_input.split(',') if x.strip()]
    
    if not to_remove:
        print("\n  No se ingresaron elementos a borrar. Lista sin cambios.")
        print(f"   {original}")
        return
    
    print(f"\n  Elementos a borrar:")
    print(f"   {to_remove}")
    
    # Eliminar elementos usando lambda
    result = remove_elements(original, to_remove)
    
    print(f"\n Lista resultante (elementos remanentes):")
    print(f"   {result}")
    
    # Mostrar qué elementos fueron eliminados
    eliminated = [elem for elem in to_remove if elem in original]
    not_found = [elem for elem in to_remove if elem not in original]
    
    if eliminated:
        print(f"\n Elementos eliminados: {eliminated}")
    if not_found:
        print(f" Elementos no encontrados en la lista: {not_found}")
    


if __name__ == '__main__':
    main()
