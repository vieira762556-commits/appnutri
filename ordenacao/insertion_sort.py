from typing import List, Sequence


def insertion_sort(values: Sequence[int]) -> List[int]:
    """Insere cada item na posição correta dentro do trecho já ordenado.

    Forma básica: guardar o item atual, deslocar itens maiores e inseri-lo.
    Para listas pequenas ou quase ordenadas, esse método evita o custo
    adicional de algoritmos mais complexos.
    """
    # Vantagem: eficiente para listas pequenas ou quase ordenadas. Desvantagem: O(n²).
    result = list(values)
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result
