from typing import List, Sequence


def selection_sort(values: Sequence[int]) -> List[int]:
    """Seleciona o menor item restante e o coloca na próxima posição.

    Forma básica: procurar o mínimo da parte não ordenada e trocar uma vez
    por rodada. Esta versão já evita trocas quando o mínimo está no lugar.
    """
    # Vantagem: simples e usa pouca memória extra. Desvantagem: O(n²), mesmo ordenado.
    result = list(values)
    for i in range(len(result) - 1):
        minimum = i
        for j in range(i + 1, len(result)):
            if result[j] < result[minimum]:
                minimum = j
        result[i], result[minimum] = result[minimum], result[i]
    return result
