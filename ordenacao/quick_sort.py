from typing import List, Sequence


def quick_sort(values: Sequence[int]) -> List[int]:
    """Particiona em torno de um pivô e ordena os trechos resultantes.

    Forma básica: escolher pivô, separar menores/iguais/maiores e repetir.
    Esta versão usa partição em três grupos (útil com duplicados) e pilha
    explícita para evitar recursão profunda; o pior caso continua O(n²).
    """
    # Vantagem: rápido na prática. Desvantagem: pior caso O(n²).
    result = list(values)
    if len(result) < 2:
        return result

    pending = [(0, len(result) - 1)]
    while pending:
        low, high = pending.pop()
        while low < high:
            pivot = result[(low + high) // 2]
            less, current, greater = low, low, high

            while current <= greater:
                if result[current] < pivot:
                    result[less], result[current] = result[current], result[less]
                    less += 1
                    current += 1
                elif result[current] > pivot:
                    result[current], result[greater] = result[greater], result[current]
                    greater -= 1
                else:
                    current += 1

            # Processa a menor partição primeiro e guarda a maior para limitar a pilha.
            if less - low < high - greater:
                if greater + 1 < high:
                    pending.append((greater + 1, high))
                high = less - 1
            else:
                if low < less - 1:
                    pending.append((low, less - 1))
                low = greater + 1
    return result
