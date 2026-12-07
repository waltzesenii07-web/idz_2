def naive_search(text: str, pattern: str) -> tuple[list[int], int]:
    """
    Наивный поиск подстроки (посимвольный сдвиг).
    Возвращает: (список индексов вхождений, число сравнений символов)
    """
    if not pattern or not text:
        return [], 0
        
    comparisons = 0
    result = []
    n, m = len(text), len(pattern)
    
    for i in range(n - m + 1):
        j = 0
        while j < m:
            comparisons += 1
            if text[i + j] != pattern[j]:
                break
            j += 1
        if j == m:
            result.append(i)
            
    return result, comparisons


def kmp_search(text: str, pattern: str) -> tuple[list[int], int]:
    """
    Поиск всех вхождений pattern в text с помощью КМП (через префикс-функцию).
    Возвращает: (список индексов вхождений, количество сравнений символов)
    """
    if not pattern or not text:
        return [], 0

    comparisons = 0
    # 1. Строим префикс-функцию (pi-массив)
    pi = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            comparisons += 1
            j = pi[j - 1]
        comparisons += 1
        if pattern[i] == pattern[j]:
            j += 1
        pi[i] = j

    # 2. Ищем паттерн в тексте
    result = []
    j = 0
    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]:
            comparisons += 1
            j = pi[j - 1]
        comparisons += 1
        if text[i] == pattern[j]:
            j += 1
        if j == len(pattern):
            result.append(i - j + 1)
            j = pi[j - 1] # Для поиска перекрывающихся вхождений

    return result, comparisons
def lcs_recursive(seq1: str, seq2: str) -> tuple[int, int]:
    """
    Наивная рекурсия для LCS (без кэширования).
    Возвращает: (длина LCS, количество рекурсивных вызовов)
    ВНИМАНИЕ: Работает только для коротких строк (L <= 12)!
    """
    ops_count = 0
    
    def _rec(i: int, j: int) -> int:
        nonlocal ops_count
        ops_count += 1
        
        if i == 0 or j == 0:
            return 0
        if seq1[i-1] == seq2[j-1]:
            return 1 + _rec(i-1, j-1)
        else:
            return max(_rec(i-1, j), _rec(i, j-1))
            
    res = _rec(len(seq1), len(seq2))
    return res, ops_count


def lcs_table(seq1: str, seq2: str) -> tuple[int, str, int]:
    """
    LCS через табличное 2D-ДП с восстановлением строки.
    Возвращает: (длина LCS, сама строка LCS, количество операций)
    """
    n, m = len(seq1), len(seq2)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    ops = 0
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            ops += 1
            if seq1[i-1] == seq2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
                
    # Восстановление ответа (traceback)
    lcs_str = []
    i, j = n, m
    while i > 0 and j > 0:
        if seq1[i-1] == seq2[j-1]:
            lcs_str.append(seq1[i-1])
            i -= 1
            j -= 1
        elif dp[i-1][j] > dp[i][j-1]:
            i -= 1
        else:
            j -= 1
            
    lcs_str.reverse()
    return dp[n][m], "".join(lcs_str), ops


def lcs_compressed(seq1: str, seq2: str) -> tuple[int, int]:
    """
    LCS с оптимизацией памяти (две строки O(min(N,M))).
    Возвращает: (длина LCS, количество операций)
    Без восстановления ответа!
    """
    # Чтобы использовать меньше памяти, сделаем seq1 самой короткой
    if len(seq1) > len(seq2):
        seq1, seq2 = seq2, seq1
        
    n, m = len(seq1), len(seq2)
    prev = [0] * (n + 1)
    curr = [0] * (n + 1)
    ops = 0
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            ops += 1
            if seq2[i-1] == seq1[j-1]:
                curr[j] = prev[j-1] + 1
            else:
                curr[j] = max(prev[j], curr[j-1])
        prev, curr = curr, prev # Меняем строки местами
        
    return prev[n], ops