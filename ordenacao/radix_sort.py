from typing import List, Sequence


def _radix_sort_nonnegative(values: List[int]) -> List[int]:
    """Ordena inteiros não negativos por dígitos, do menos ao mais significativo."""
    result = list(values)
    if not result:
        return result

    exponent = 1
    maximum = max(result)
    while maximum // exponent > 0:
        output = [0] * len(result)
        counts = [0] * 10
        for value in result:
            counts[(value // exponent) % 10] += 1
        for i in range(1, 10):
            counts[i] += counts[i - 1]
        for value in reversed(result):
            digit = (value // exponent) % 10
            counts[digit] -= 1
            output[counts[digit]] = value
        result = output
        exponent *= 10
    return result


def radix_sort(values: Sequence[int]) -> List[int]:
    """Ordena por dígitos sem comparar os valores entre si.

    Forma básica: aplicar uma ordenação estável a cada dígito, começando
    pelas unidades. Esta versão separa negativos e não negativos, ordena
    suas magnitudes e reúne os resultados na ordem correta.
    """
    # Vantagem: O(d·n), sem comparar elementos. Desvantagem: depende dos dígitos e usa memória extra.
    negatives = [-value for value in values if value < 0]
    non_negatives = [value for value in values if value >= 0]
    sorted_negatives = _radix_sort_nonnegative(negatives)
    return (
        [-value for value in reversed(sorted_negatives)]
        + _radix_sort_nonnegative(non_negatives)
    )
