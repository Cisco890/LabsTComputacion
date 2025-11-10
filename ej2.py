
from typing import List


def power_list(numbers: List[int], n: int) -> List[int]:
    """Calcula la potencia n-ésima de cada elemento usando lambda.
    
    Args:
        numbers: Lista de números enteros
        n: Exponente para elevar cada número
    
    Returns:
        Nueva lista con cada elemento elevado a la potencia n
    """
    return list(map(lambda x: x ** n, numbers))


def main():
    # Lista de ejemplo
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    print("=" * 60)
    print("CÁLCULO DE POTENCIA N-ÉSIMA CON LAMBDA")
    print("=" * 60)
    
    # Mostrar lista original
    print(f"\n Lista original: {numbers}")
    
    # Solicitar el valor de n
    print("\n" + "-" * 60)
    try:
        n = int(input("Ingresa el valor de n (potencia a calcular): "))
        
        # Calcular potencias usando lambda
        result = power_list(numbers, n)
        
        # Mostrar resultado
        print(f"\n Resultado (cada elemento elevado a la potencia {n}):")
        print(f"   {result}")
        
        # Mostrar algunos ejemplos del cálculo
        print(f"\n Ejemplos:")
        for i in range(min(3, len(numbers))):
            print(f"   {numbers[i]}^{n} = {result[i]}")
        
      
        
    except ValueError:
        print("\n Error: Debes ingresar un número entero válido.")
    except Exception as e:
        print(f"\n Error: {e}")


if __name__ == '__main__':
    main()
