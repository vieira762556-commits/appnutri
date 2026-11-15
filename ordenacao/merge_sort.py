from typing import List, Sequence


def merge_sort(values: Sequence[int]) -> List[int]:
    """Divide a lista, ordena cada metade recursivamente e intercala as partes.

    Forma básica: dividir até sobrar um item e combinar as metades ordenadas.
    A intercalação linear garante O(n log n); versões para alto desempenho
    podem reutilizar um buffer para reduzir alocações temporárias.
    """
    # Vantagem: O(n log n) garantido e estável. Desvantagem: requer memória extra O(n).
    if len(values) <= 1:
        return list(values)

    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    merged: List[int] = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
