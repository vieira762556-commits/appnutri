from typing import List, Sequence


def heap_sort(values: Sequence[int]) -> List[int]:
    """Cria um heap máximo e move repetidamente seu maior item para o fim.

    Forma básica: construir o heap, trocar a raiz com o último item e
    restaurar a propriedade do heap. A construção em baixo para cima é O(n).
    """
    # Vantagem: O(n log n) no pior caso e memória auxiliar constante. Desvantagem: não é estável.
    result = list(values)
    size = len(result)

    def sift_down(root: int, end: int) -> None:
        while 2 * root + 1 < end:
            child = 2 * root + 1
            if child + 1 < end and result[child] < result[child + 1]:
                child += 1
            if result[root] >= result[child]:
                return
            result[root], result[child] = result[child], result[root]
            root = child

    for root in range(size // 2 - 1, -1, -1):
        sift_down(root, size)
    for end in range(size - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        sift_down(0, end)
    return result
