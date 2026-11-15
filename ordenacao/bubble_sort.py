from typing import List, Sequence


def bubble_sort(values: Sequence[int]) -> List[int]:
    """Compara vizinhos e empurra o maior item restante para o fim.

    Forma básica: repetir as comparações adjacentes até ordenar tudo.
    Otimização: encerra se uma rodada não fizer trocas e reduz o trecho
    percorrido, pois o final já está ordenado.
    """
    # Vantagem: pode parar cedo em listas quase ordenadas. Desvantagem: O(n²) em geral.
    result = list(values)
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result
