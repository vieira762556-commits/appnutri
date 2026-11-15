from typing import List, Sequence


def counting_sort(values: Sequence[int]) -> List[int]:
    """Conta quantas vezes cada inteiro aparece e reconstrói a lista ordenada.

    Forma básica: criar contadores para o intervalo, contar ocorrências e
    emitir cada valor conforme sua frequência. O deslocamento pelo mínimo
    permite ordenar inteiros negativos sem alterar o algoritmo.
    """
    # Vantagem: O(n + k), rápido quando o intervalo k é pequeno. Desvantagem: memória depende de k.
    if not values:
        return []
    minimum, maximum = min(values), max(values)
    counts = [0] * (maximum - minimum + 1)
    for value in values:
        counts[value - minimum] += 1
    return [
        value + minimum
        for value, count in enumerate(counts)
        for _ in range(count)
    ]
