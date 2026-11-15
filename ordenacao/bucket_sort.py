from math import isqrt
from typing import List, Sequence

from .insertion_sort import insertion_sort


def bucket_sort(values: Sequence[int]) -> List[int]:
    """Distribui os números em baldes, ordena cada balde e combina os resultados.

    Forma básica: mapear cada valor a um balde, ordenar os baldes e concatenar.
    O desempenho é melhor quando os dados se distribuem entre vários baldes;
    aqui, cada balde é ordenado por insertion sort.
    """
    # Vantagem: quase linear com distribuição uniforme. Desvantagem: depende da distribuição dos valores.
    if len(values) < 2:
        return list(values)

    minimum, maximum = min(values), max(values)
    if minimum == maximum:
        return list(values)
    bucket_count = isqrt(len(values)) or 1
    buckets: List[List[int]] = [[] for _ in range(bucket_count)]
    value_range = maximum - minimum + 1

    for value in values:
        index = (value - minimum) * bucket_count // value_range
        buckets[min(index, bucket_count - 1)].append(value)

    result: List[int] = []
    for bucket in buckets:
        result.extend(insertion_sort(bucket))
    return result
